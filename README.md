# RionDS

Monte Carlo determination of the true statistical uncertainty of a half-life measured with the
Schottky noise-power add-up technique in ion storage rings.

RionDS takes the single-ion parameters of a measurement (obtained with
[RionSiS](https://github.com/GSI-Nuclear-Astrophysics/RionSiS)), simulates the whole experiment
`n_trials` times (Poisson-distributed ions per injection, exponential decay times, staircase signal with the
quadrature noise model, summation of all injections) and fits every simulated add-up curve with
`A exp(-t/tau) + C`. The result is

| Quantity | Meaning |
|---|---|
| `sigma_true` | standard deviation of the fitted lifetime over the trials |
| `sigma_fit` | mean error returned by the fit of one trial |
| `rho = sigma_true / sigma_fit` | correction factor of the fit error |
| `sigma_corr = sigma_fit(real) * rho` | corrected uncertainty of the measured lifetime |
| `sigma_MLE` | spread of the unbinned maximum-likelihood lifetime of the same simulated decays (best possible precision) |

and the half-life in the ion rest frame, `T1/2 = tau ln2 / gamma`.

RionDS is derived from `decaysim` by S. Sanjari
([github.com/xaratustrah/decaysim](https://github.com/xaratustrah/decaysim),
DOI [10.5281/zenodo.17310310](https://doi.org/10.5281/zenodo.17310310)) and is distributed under the same
license (GPL-3.0).

## Installation

```
git clone https://github.com/GSI-Nuclear-Astrophysics/RionDS.git
cd RionDS
pip install .
```

Python 3.10 or newer. Dependencies: numpy, scipy, matplotlib, pydantic (v2), toml, loguru, tqdm.

## Usage

```
rionds parameters.toml        # or: python -m rionds parameters.toml
```

The parameter file has a `[params]` table (experiment and simulation) and an optional `[settings]` table
(output). Unknown keys are rejected. The RionSiS analysis notebook writes this file; ready-made inputs of the
72Ge measurement are in [examples/](examples/):

```
rionds examples/params_72ge_long.toml
rionds examples/params_72ge_short.toml
```

Each run takes about two minutes and is deterministic (fixed seed). The outputs are written to `out/` and
are `<tag>summary.txt`, histograms of the lifetime deviation, of the fit error, of the pull, of `rho` and of the
MLE (png and svg), example single injections (`multi_decay_trial_NNNN`) and summed curves
(`trial-NNNN_summed`).

### Parameters, `[params]`

All amplitudes are in the units of the RionSiS signal.

| Key | Default | Meaning |
|---|---|---|
| `tau_seed` | required | lab-frame lifetime used in the simulation [s], from the fit of the measured add-up curve |
| `timestep` | required | time bin [s] |
| `n_sim_steps` | required | number of time bins |
| `n_sim` | required | number of summed injections |
| `mean_ion_number` | required | mean number of ions per injection at t = 0 (Poisson) |
| `mean_bkgnd` | required | level I0 of an injection without ions |
| `mean_ion` | required | level I1 = I0 + A1 with one ion |
| `stdv_bkgnd` | required | noise sigma(I0) = sigma0 A1 of an empty bin |
| `stdv_ion` | required | noise growth per ion, sigma(I1) = k A1; the noise of n ions is sqrt(sigma(I0)^2 + (n sigma(I1))^2) |
| `ion_number_r` | 0 | width of a negative-binomial ion-number distribution (0 = Poisson) |
| `sigma_fit_real` | none | fit error of the lifetime of the measured data [s]; enables `sigma_corr` and `T1/2` |
| `fit_t_start` | 0 | first time used in the fit [s] |
| `exp_data_file` | none | `.npz` with the measured summed curve (`y`, `n_sim_steps` bins), overlaid in the plots |
| `gamma` | 1.3957 | Lorentz factor, lab to rest frame |
| `n_decay_steps` | 1 | 1: the bin of a decay contains the fraction of the bin the ion was alive (intermediate frame); 0: step at the bin boundary |
| `empty_shots_probability` | 0 | probability of additional empty injections |
| `n_trials` | 1000 | number of simulated experiments |
| `seed` | 1 | random seed of the run (any integer; results are reproducible for a given seed) |

### Settings, `[settings]`

| Key | Default | Meaning |
|---|---|---|
| `output_path` | `./out` | output folder |
| `output_tag` | empty | prefix of all output files |
| `n_trial_plots` | 3 | number of summed curves plotted |
| `n_injection_plots` | 10 | number of single injections plotted (first trial) |
| `plot_limit_injection`, `plot_limit_sum` | whole record | right end of the plots [s] |
| `figure_formats` | `["png"]` | image formats |
| `save_npz` | false | also save the plotted summed curves as `.npz` |

## Reproducing the 72Ge numbers

The files in [examples/](examples/) are the exact inputs of the 72Ge analysis. The expected results are

| Setting | `sigma_true` [ms] | `sigma_fit` [ms] | `rho` | `sigma_corr` [ms] | `T1/2` [ms] |
|---|---|---|---|---|---|
| long | 1.410 | 1.056 +- 0.080 | 1.335 +- 0.030 | 1.440 | 24.411 +- 0.715 |
| short | 3.175 | 1.862 +- 0.188 | 1.705 +- 0.038 | 3.387 | 25.031 +- 1.682 |

`pytest` runs the unit tests; `python tests/check_examples.py` reruns both examples and compares with these values.

## Citation

See [CITATION.cff](CITATION.cff). Please cite this software and the original decaysim.

## License

GPL-3.0, see [LICENSE](LICENSE).
