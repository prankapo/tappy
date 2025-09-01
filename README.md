# Tappy
Tappy, short for "**Ta**ngling **P**rogram in **Py**thon, is a program which converts a markup file containing a valid
literate program to a *tangled* program which can be read by a compiler or an interpreter. Tappy only performs
*tangling* operation. It does not perform *weaving*. This is a delibrate choice: with the advent of improved syntax
highlighting support and language intelligence tools like LSP, a markup file containing Markdown, Asciidoc or RST
content can be read as it is in its raw form, both in an editor, and on documentation hosting platforms like Github and
Read the docs.  

To check how Tappy is different from other literate programming tools like WEB/CWEB, noweb, org-mode, and Jupyter
notebooks, check [docs](docs.md).  

At present, only Markdown files are supported.  


## Installation and test
To install Tappy, run `bash install.sh`.  
To test the version of Tappy in `tappy/`, run `bash test.sh`. 


## Usage
```
usage: tappy [-h] [-d] [-v] [file]

positional arguments:
  file           Input file to tangle

options:
  -h, --help     show this help message and exit
  -d, --debug    Enable debug mode; print intermediate results for debugging
  -v, --version  show program's version number and exit

Usage Examples:
        tappy4md document.md
```


## Uninstalling and cleaning the directory
To uninstall tappy, run `bash uninstall.sh`.  
To clean `tests/` directory, run `bash clean-dir.sh`.