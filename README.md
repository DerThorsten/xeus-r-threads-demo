# xeus-r with threads

A JupyterLite site whose R kernel (xeus-r) is built with threads: R packages
that use threads run on several cores in the browser.

Experimental. The packages come from the emscripten-forge channel
`7x-experimental` (emscripten 7), flavor `pthreads`.

- `environment.yml`: the packages of the kernel.
- `content/r_threads.ipynb`: a vine copula fit with `rvinecopulib`, on one
  core and on four.
- `isolate.py`: threads need a cross-origin isolated page; GitHub Pages cannot
  send the headers for that, so a service worker
  ([coi-serviceworker](https://github.com/gzuidhof/coi-serviceworker)) adds them.
  JupyterLite's own service worker is switched off in `jupyter-lite.json`.

Build and look at it locally:

    pixi run build
    pixi run serve

Known limits: at most 8 threads at the same time, Chromium-based browsers
tested only. The Python counterpart is
[xeus-python-threads-demo](https://github.com/DerThorsten/xeus-python-threads-demo).
