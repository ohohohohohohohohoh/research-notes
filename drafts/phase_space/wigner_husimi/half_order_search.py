"""Variational diagnostic, with continuum STFT normalization dq dp/(2*pi).

Hermite wave functions fix a physical, finite-energy search space. On the
position grid we form translations with zero padding (no wraparound), and
Fourier transform each product. A ratio above one needs continuum validation.
"""
import argparse
import math

import torch
from torch.nn.functional import pad


def search(args):
    torch.manual_seed(args.seed)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dtype = torch.float64 if args.double else torch.float32
    x = torch.linspace(-args.extent, args.extent, args.grid, device=device, dtype=dtype)
    dx = 2 * args.extent / (args.grid - 1)
    vacuum = torch.exp(-x.square() / 2) / math.pi**0.25
    basis = [vacuum, math.sqrt(2) * x * vacuum]
    for n in range(1, args.dimension - 1):
        basis.append(math.sqrt(2 / (n + 1)) * x * basis[-1]
                     - math.sqrt(n / (n + 1)) * basis[-2])
    basis = torch.stack(basis).to(torch.complex128 if args.double else torch.complex64)
    vacuum = basis[0].reshape(1, -1)
    fft_length = args.fft

    def shifted(wave):
        count = x.numel()
        return pad(wave, (count - 1, count - 1)).unfold(-1, count, 1)

    vacuum_windows = shifted(vacuum)

    def ratios(coeffs):
        psi = coeffs @ basis
        psi = psi / (psi.abs().square().sum(dim=1, keepdim=True) * dx).sqrt()
        products = psi[:, None, :] * shifted(psi.flip(-1)).conj()
        amplitudes = psi[:, None, :] * vacuum_windows
        def norm(rows):
            return torch.fft.fft(rows, n=fft_length).abs().sum(dim=(1, 2)) * dx / fft_length
        return 2 * norm(products) / norm(amplitudes).square()

    if args.check_load:
        coeffs = torch.load(args.check_load, map_location=device, weights_only=True).to(basis.dtype)
        if coeffs.shape[1] != args.dimension:
            raise ValueError("dimension must match the stored Hermite coefficients")
        with torch.no_grad():
            values = ratios(coeffs)
            print("continuum-grid check, min/median/max:",
                  *[round(float(v), 10) for v in (values.min(), values.median(), values.max())])
        return

    with torch.no_grad():
        initial = torch.randn(args.batch, args.dimension, dtype=basis.dtype, device=device)
        initial[0].zero_()
        initial[0, 0] = 1
        initial[1].zero_()
        initial[1, args.dimension - 1] = 1
        # Additional starts impose parity, suppress high levels, or use packets.
        for i in range(2, args.batch):
            if i % 6 == 2:
                initial[i, 1::2] = 0
            elif i % 6 == 3:
                initial[i, ::2] = 0
            elif i % 6 == 4:
                initial[i] *= torch.exp(-torch.arange(args.dimension, device=device)/3)
                initial[i, 0] += 1
            elif i % 6 == 5:
                f = sum(torch.exp(-(x-a)**2/(2*w*w)+1j*b*x)
                        for a,b,w in [(-3.,1.,0.55),(2.,-1.,1.8),(0.,3.,0.9)])
                initial[i] = basis.conj() @ f * dx
        mask = torch.ones_like(initial)
        if args.sector == "odd":
            mask[:, ::2] = 0
        if args.sector == "even":
            mask[:, 1::2] = 0
        if args.sector == "no-vacuum":
            mask[:, 0] = 0
        initial *= mask
        tiny = initial.abs().sum(dim=1) == 0
        initial[tiny] = torch.randn_like(initial[tiny]) * mask[tiny]
        initial /= initial.norm(dim=1, keepdim=True)
    coeffs = initial.detach().requires_grad_()
    opt = torch.optim.Adam([coeffs], lr=args.rate)
    for k in range(args.steps + 1):
        values = ratios(coeffs * mask)
        if k in (0, args.steps // 2, args.steps):
            print(k, "min/median/max", *[round(float(v.detach()), 8)
                  for v in (values.min(), values.median(), values.max())], flush=True)
        if k == args.steps:
            if args.save:
                torch.save((coeffs*mask).detach().cpu(), args.save)
            break
        opt.zero_grad()
        (-values.log().sum()).backward()
        opt.step()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    for key, default in (("seed", 41), ("dimension", 28), ("grid", 151),
                         ("fft", 256), ("batch", 12), ("steps", 240)):
        p.add_argument("--" + key, type=int, default=default)
    p.add_argument("--extent", type=float, default=13.5)
    p.add_argument("--rate", type=float, default=0.026)
    p.add_argument("--sector", choices=["all","odd","even","no-vacuum"], default="all")
    p.add_argument("--double", action="store_true")
    p.add_argument("--save")
    p.add_argument("--check-load")
    search(p.parse_args())
