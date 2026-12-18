"""Run the research agenda. Only the Wolfram oracle and Python stdlib are needed."""

import argparse
import json
import os
import shutil
import subprocess
from fractions import Fraction
from itertools import chain
from pathlib import Path
from tempfile import NamedTemporaryFile

from agenda import Agenda, ExperimentError

HERE = Path(__file__).resolve().parent
PLANE_MODEL = {
    "dimension": 2, "metric": "euclidean", "center_domain": "whole_plane",
    "boundary": "closed", "premise": "each_pair_has_a_center",
    "claim": "all_share_one_center",
}
LINE = "line-estimation"
PLANE = "plane-estimation"


def wolfram(mode, *args):
    executable = os.environ.get("WOLFRAMSCRIPT") or shutil.which("wolframscript")
    if not executable:
        raise ExperimentError("未找到 wolframscript；可用 WOLFRAMSCRIPT 指定路径")
    command = [executable, "-file", str(HERE / "geometry.wl"), mode]
    if args:
        # A leading negative number is parsed as a wolframscript option on Windows.
        command.append("values=" + ",".join(map(str, args)))
    try:
        run = subprocess.run(command, capture_output=True, text=True, encoding="utf-8",
                             errors="replace", timeout=60, check=True)
        return json.loads(run.stdout)
    except subprocess.CalledProcessError as error:
        details = (error.stderr or error.stdout or "").strip()
        raise ExperimentError(f"Wolfram {mode}: exit {error.returncode} {details}") from error
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        raise ExperimentError(f"Wolfram {mode}: {error}") from error


def prove_line():
    checks = wolfram("line")
    if not (checks["covers_interval"] and checks["endpoint_lower_bound"]):
        raise ExperimentError("直线命题未通过精确核验")
    return "line_proved", {"question": LINE, **checks}


def probe(half_span, height):
    points = [[-half_span, 0], [half_span, 0], [0, height]]
    checks = wolfram("probe", *chain.from_iterable(points))
    return "probe_result", {"question": PLANE, "height": height, **checks}


def solve_minimax(points):
    checks = wolfram("minimax", *chain.from_iterable(points))
    return "minimax_solved", {"points": points, **checks}


def check_transfer(question, radius, unit, points):
    radius = Fraction(radius)
    checks = wolfram("site", radius.numerator, radius.denominator, *chain.from_iterable(points))
    refuted = all(checks["each_pair"]) and not checks["all_together"]
    return "transfer_result", {"question": question, "refuted": refuted, "unit": unit, **checks}


def validate_questions(cards, existing=()):
    ids = {LINE, PLANE, *existing}
    for card in cards:
        if not isinstance(card["id"], str) or not card["id"] or card["id"] in ids:
            raise ValueError(f"问题标识重复或无效 {card['id']!r}")
        ids.add(card["id"])
        if not card["title"] or not card["unit"] or Fraction(card["radius"]) <= 0:
            raise ValueError(f"问题需要标题、长度单位和正服务半径 {card['id']}")
        if set(card["roles"]) != {"points", "center", "radius"}:
            raise ValueError(f"缺少对象映射 {card['id']}")
        if not set(PLANE_MODEL).issubset(card["model"]):
            raise ValueError(f"问题模型字段不完整 {card['id']}")


def match_transfer(board, event):
    # Respond to either arrival order. A title or shared vocabulary is never
    # sufficient to discharge an obligation in the target domain.
    if event["kind"] not in {"witness", "target_opened"}:
        return
    other_kind = "target_opened" if event["kind"] == "witness" else "witness"
    for other in [e for e in board.events if e["kind"] == other_kind]:
        witness, target = (event, other) if other_kind == "target_opened" else (other, event)
        card, fact = target["data"], witness["data"]
        if card["model"] != fact["model"]:
            continue
        args = dict(question=card["id"], radius=card["radius"],
                    unit=card["unit"], points=fact["points"])
        board.propose("check_transfer", args, [witness["id"], target["id"]],
                      "三个对象的角色与约束可逐项对应。先按目标半径换算，再分别检验两两覆盖和全体覆盖。")


def make_agenda(half_span, max_height, transfer):
    board = Agenda()
    board.actions.update(prove_line=prove_line, probe=probe,
                         solve_minimax=solve_minimax, check_transfer=check_transfer)

    def plan(board, event):
        kind, data, parent = event["kind"], event["data"], [event["id"]]
        if kind == "line_opened":
            board.propose("prove_line", {}, parent, "先核验一维候选集两端所给的上界和下界。")
        elif kind == "line_proved":
            board.record("plane_opened", dict(id=PLANE,
                         title="平面上每个有限候选集的最优最坏误差也等于直径的一半吗？"), parent)
        elif kind == "plane_opened":
            board.propose("probe", dict(half_span=half_span, height=1), parent,
                          "保留直线上两个候选位置，引入偏离直线的第三个位置。")
        elif kind == "probe_result":
            if not data["covered"]:
                board.record("witness", dict(question=PLANE, points=data["points"],
                             radius=data["radius"], model=PLANE_MODEL), parent)
            elif data["height"] < max_height:
                board.propose("probe", dict(half_span=half_span, height=data["height"] + 1),
                              parent, "本例仍能覆盖，提高第三点的高度，检验更远的偏离。")
            else:
                board.record("search_exhausted", dict(question=PLANE, max_height=max_height,
                             reason="指定范围内未找到反例，普遍命题留待研究。"), parent)
        elif kind == "witness":
            board.propose("solve_minimax", dict(points=data["points"]), parent,
                          "半直径在该实例失效，求此实例真正的最小覆盖半径。")

    board.observers.append(plan)
    if transfer:
        board.observers.append(match_transfer)
    return board


def question_states(events):
    states = {}
    for event in events:
        kind, data = event["kind"], event["data"]
        if kind in {"line_opened", "target_opened", "plane_opened"}:
            states[data["id"]] = "open"
        elif kind == "line_proved":
            states[data["question"]] = "proved"
        elif kind == "witness" or (kind == "transfer_result" and data["refuted"]):
            states[data["question"]] = "refuted"
    return states


def run_study(cards, half_span=2, max_height=6, budget=20, transfer=True, previous=None):
    if half_span < 1 or max_height < 1 or budget < 0:
        raise ValueError("half-span、max-height 须为正整数，budget 须为非负整数")
    board = make_agenda(half_span, max_height, transfer)
    if previous is not None:
        if previous["format"] != 1:
            raise ValueError("不支持的记录格式")
        board.restore(previous["events"])
    validate_questions(cards, question_states(board.events))
    for card in cards:
        board.record("target_opened", card)
    if previous is None:
        board.record("line_opened", dict(id=LINE, title="一维定位的最优最坏误差是多少？",
                     source="../../drafts/optics/phase_unwrapping/COUNTEREXAMPLES.md",
                     scope="非空紧候选集，绝对距离，估计点可以自由选择"))
    stop = board.run(budget)
    return dict(format=1, settings=dict(half_span=half_span, max_height=max_height, budget=budget,
                              transfer=transfer), stop=stop,
                questions=question_states(board.events), events=board.events)


def write_trace(path, result):
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
        temporary = Path(f.name)
        try:
            json.dump(result, f, ensure_ascii=False, indent=2)
        except BaseException:
            f.close()
            temporary.unlink(missing_ok=True)
            raise
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--questions", type=Path, help="本次新增的问题卡 JSON")
    cli.add_argument("--resume", type=Path, help="由已保存的记录继续，可同时登记新问题")
    cli.add_argument("--half-span", type=int)
    cli.add_argument("--max-height", type=int)
    cli.add_argument("--budget", type=int, default=20)
    cli.add_argument("--no-transfer", action="store_true")
    cli.add_argument("--trace", type=Path, help="将完整事件记录写入指定 JSON 文件")
    args = cli.parse_args()
    try:
        previous = json.loads(args.resume.read_text(encoding="utf-8")) if args.resume else None
        if previous and (args.half_span is not None or args.max_height is not None or args.no_transfer):
            raise ValueError("续跑沿用原搜索策略；可调整本轮预算或增加问题卡")
        settings = previous["settings"] if previous else {
            "half_span": 2 if args.half_span is None else args.half_span,
            "max_height": 6 if args.max_height is None else args.max_height,
            "transfer": not args.no_transfer}
        path = args.questions or (None if previous else HERE / "questions.json")
        cards = json.loads(path.read_text(encoding="utf-8")) if path else []
        result = run_study(cards, settings["half_span"], settings["max_height"], args.budget,
                           settings["transfer"], previous)
        if args.trace:
            write_trace(args.trace, result)
    except (KeyError, OSError, TypeError, ValueError, ZeroDivisionError) as exc:
        cli.error(str(exc))
    print(json.dumps({k: result[k] for k in ("stop", "questions")}, ensure_ascii=False))
    start = len(previous["events"]) if previous else 0
    new_events = result["events"][start:]
    for event in new_events:
        if event["kind"] in {"probe_result", "minimax_solved", "transfer_result", "execution_error"}:
            print(event["kind"], json.dumps(event["data"], ensure_ascii=False))
    return int(any(event["kind"] == "execution_error" for event in new_events))


if __name__ == "__main__":
    raise SystemExit(main())
