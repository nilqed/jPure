# jPure
Jupyter kernel for the Pure language (pure-lang)

:warning: :construction: 

## Prerequisites
The following items are assumed to be already installed 
(check with command after colon):

1. `python3`     : `  python --version`
2. `jupyter`     : `  jupyter --version`
3. `requests`    : `  pip3  show requests`
4. `pure`        : `  pure --version`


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
    
## Start
After installation try e.g. 

    $ cd /tmp (or any directory where you want to store the notebook)
    $ jupyter notebook
   
choose `jPure` 



:date: 07-AUG-2026