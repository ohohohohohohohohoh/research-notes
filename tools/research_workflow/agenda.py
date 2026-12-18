"""Small, single-process agenda with an append-only causal record."""

import json
from collections import deque
from copy import deepcopy


class ExperimentError(Exception):
    """A tool failed to return a usable scientific result."""


class Agenda:
    def __init__(self):
        self.events = []
        self.pending = deque()
        self.actions = {}
        self.observers = []
        self.task_keys = set()

    def record(self, kind, data, parents=(), completed_task=None):
        parents = list(dict.fromkeys(parents))
        if any(type(i) is not int or i < 1 or i > len(self.events) for i in parents):
            raise ValueError("Evidence must already exist")
        event = dict(id=len(self.events) + 1, kind=kind, parents=parents,
                     data=deepcopy(data))
        if completed_task is not None:
            event["completed_task"] = completed_task
        self.events.append(event)
        for observer in self.observers:
            observer(self, event)
        return event["id"]

    @staticmethod
    def task_key(action, parameters, parents):
        return json.dumps([action, parameters, sorted(set(parents))], sort_keys=True)

    def propose(self, action, parameters, parents, reason):
        # The same parameters can warrant another experiment on revised evidence.
        parents = sorted(set(parents))
        key = self.task_key(action, parameters, parents)
        if key in self.task_keys:
            return
        if action not in self.actions:
            raise ValueError(f"Unknown experiment: {action}")
        self.task_keys.add(key)
        task = self.record("task", dict(action=action, parameters=parameters,
                                        reason=reason), parents)
        self.pending.append(task)

    def restore(self, events):
        """Rebuild a queue without firing old observers or repeating old experiments."""
        if self.events:
            raise ValueError("Restore requires an empty agenda")
        tasks, done = [], set()
        for number, event in enumerate(events, 1):
            if event["id"] != number or any(type(i) is not int or not 1 <= i < number
                                            for i in event["parents"]):
                raise ValueError("Invalid causal history")
            if event["kind"] == "task":
                data = event["data"]
                if data["action"] not in self.actions:
                    raise ValueError(f"Unavailable action {data['action']}")
                self.task_keys.add(self.task_key(data["action"], data["parameters"], event["parents"]))
                tasks.append(number)
            if "completed_task" in event:
                task = event["completed_task"]
                if task not in tasks or task in done or event["parents"] != [task]:
                    raise ValueError("Invalid task result")
                done.add(task)
        self.events = deepcopy(events)
        self.pending.extend(task for task in tasks if task not in done)

    def run(self, budget):
        if budget < 0:
            raise ValueError("Negative experiment budget")
        executed = 0
        while self.pending and executed < budget:
            task = self.pending.popleft()
            data = self.events[task - 1]["data"]
            executed += 1
            try:
                kind, result = self.actions[data["action"]](**data["parameters"])
            except ExperimentError as error:
                self.record("execution_error", dict(message=str(error)), [task], completed_task=task)
                continue
            self.record(kind, result, [task], completed_task=task)
        return dict(executed=executed, pending=list(self.pending),
                    stopped="budget" if self.pending else "agenda_empty")
