# jPure
Jupyter kernel for the Pure[^3] language (pure-lang)

:warning: :construction: 

## Prerequisites
The following items are assumed to be already installed 
(check with command after colon):

1. `python3`     : `  python --version`
2. `jupyter`     : `  jupyter --version`
3. `requests`    : `  pip3  show requests`
4. `pure`        : `  pure --version`

Required: Pure 0.71 / LLVM 20+ 

See https://github.com/agraef/pure-lang/pull/44

Older versions may work, however, were not tested. For all versions the
`runtime.h` is expected to be in `/usr/local/include/pure`, otherwise 
one has to adjust the path in `ews.pure`!

The `requests` library is a also required, however, it is usually installed
when installing `jupyter`. Otherwise install it using `pip3`.


## Installation
There are three files necessary:

1. `jpure.py`    ` -- ` the wrapper kernel (python3)
2. `ews.pure`    ` -- ` the embedded webserver (POPEN in `jpure.py`)
3. `kernel.json` ` -- ` the kernel spec

To install them, clone and cd to this repo and either run `./ìnstall.sh` or 
perform the commands manually:

    # Install kernel.json
    jupyter kernelspec install ./ --name='jpure' --user

    # Check if jpure is in the list (optional)
    jupyter kernelspec list

    # Search for Python user site 
    PYUSRSITE=$(python3 -m site --user-site)

    # Copy kernel and server
    mkdir -p -v $PYUSRSITE/jpure
    cp -v ./jpure.py $PYUSRSITE/jpure
    cp -v ./ews.pure $PYUSRSITE/jpure
    

### venv
You can also use a virtual environment of course:

    python3 -m venv myvenv/jpure
    source myvenv/jpure/bin/activate
    pip3 install jupyter  
    jupyter kernelspec install ./ --name='jpure' --sys-prefix
    PYUSRSITE=$(python3 -c "import site; print(site.getsitepackages()[0])")
    mkdir -p -v $PYUSRSITE/jpure
    cp -v ./jpure.py $PYUSRSITE/jpure
    cp -v ./ews.pure $PYUSRSITE/jpure    
    

## Start
After installation try e.g. 

    $ cd /tmp (or any directory where you want to store the notebook)
    $ jupyter notebook
   
choose `jPure` 

Wait until the `listening` messages appear on the terminal screen before
entering `Pure` commands into the notebook.


![jpure_test](./docs/jpure_test.png)

   `TAB` -> completion
   `Shift-TAB` -> inspect
   

## Implementation
Instead of implementing the kernel in C itself, we use 
IPython's kernel machinery[^1] and EWS[^2] 
(a single .h File C Embeddable Web Server) for the
communication with Pure[^3]. Maybe there is a better solution in the future,
however, it's working well for the moment. 


:date: 07-AUG-2026


[^1]:https://jupyter-client.readthedocs.io/en/stable/wrapperkernels.html
[^2]:https://github.com/hellerf/EmbeddableWebServer
[^3]:https://github.com/agraef/pure-lang