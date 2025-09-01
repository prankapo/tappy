## Terminology
Refer to Knuth's seminal paper on Literate Programming, followed by Norman Ramsey's paper "Literate Programming
Simplified". A few important terms related to tangling operation are described now. All of these terms have been
described by Donald Knuth and Silvio Levy in the documentation of WEB and CWEB systems of literate programming.  
1. A markup file containing a program to be tangled-out of it is called a literate program file. The source file which
   comes out of it by tangling operation contains a structured program which is said to have been tangled-out of the
   file.  
2. In a literate program, source code is split across the file in several blocks or chunks. A chunk may have a name
   associated with it; using this name, other named or unnamed chunks can refer to the block. During tangling process,
   each reference is replaced with the contents of the block it refers to. Unnamed chunks form the base or stem of the
   program which is then expanded by expansion of references. This makes tangling software glorified macro expansion
   programs. 
3. Definition extension: If a named block is defined more than once in a literate program, the tangling operation should
   append the contents of the blocks in the order they occur to form the definition of the name.  
4. Backreferences in source file are references to the line number in the literate program from the where the line in
   tangled code has been taken. For example, consider a line in tangled code `foo.c` 
   ```C
   char a = 0x3f;  // line 82 in foo.md
   ```
   The comment tells us that the line was 82nd line from top in the literate program `foo.md`. Output of a compiler or
   an interpreter tells us which line in the source code has an issue; the backreferences tell us the position of the
   line in the literate program, allowing us to make the relevant changes in the literate program.  
5. Completion of partial names: A sequence is often written by writing its first few elements followed by ellipses
   ($a_0, a_1, a_2, \ldots$). It is assumed that the first few elements sufficiently describe how the $n\text{th}$
   element can be obtained. A literate program might involve names of program text which are big, so typing them in
   whole without errors when extending their definition or referencing them would be a problem. In his papers Knuth
   mentioned how WEB (and CWEB) work such that names need to be written in their entirety: if a portion of a name is
   enough to determine which program-text or chunk we are talking about, then we just need to write it prefixed and/or
   suffixed with ellipses. For example: `<<Recursively iterate over the text to expand macros>>` can be referenced by
   `<<Recuresively ... expand macros>>` or `<<... expand macros>>`.
6. Smart indentation: If a tangling program simply expands the references by replacing every occurrence of a reference
   with its definiton, the definition might end up being incorrectly indented. This can lead to runtime errors if the
   block was in a langauge like Python, where correct level of indentation determines the context of a statement. This
   also causes readability issues when the developer refers back to the tangled-up source code. A tangling program
   should consider prefix and suffix of a reference: the definition of a name should be indented by $n_p$ number of
   spaces, where $n_p$ is the number of characters prefixing  a reference. Therefore, a block
   ```C
   int c = /* <<A complex bit-shift operation>> */;
   ```
   with the definition of `<<A complex bit-shift operation>>` being
   ```C
   (k << 1) | (j >> i) |
   (d << 4);
   ```
   should be expanded as
   ```C
   int c = (k << 1) | (j >> i) |
             (d << 4);;
   ```
   and neither as (as done by Noweb when inserting backreferences; e.g., `notangle foo.md -Rmain.py -L'\r\b# %L in %F%N'`)
   ```C
   int c = (k << 1) | (j >> i) |
   (d << 4);;
   ```
   nor as (as done by Org-babel-tangle)
   ```C
   int c = (k << 1) | (j >> i) |
   int c = (d << 4);
   ```
   The difference in the correct and incorrect indentation appears to be trivial, but it becomes non-trivial when
   issues crop up because of it in languages sensitive to indentation.  

Further idea about how programs can be written in a literate manner can be understood by going through the sample/test
programs in `tests/` directory.  


## Motivation
Tappy is the result of about 2 years work done on developing and working with literate programming tools. Before this
program, I had been used noweb, org-mode and Jupyter notebooks. Though each of the tools are marvellous feats of
engineering which have popularized literate programming, I found them lacking in certain areas. I will briefly mention
these issues.  
1. Noweb: Certain portions of Noweb have been written in Icon programming language, which, though an interesting
   language, is not a widespread general purpose language like C or Python. To extend Noweb, one needs to make use of
   command-line tools like `sed`. It does not respect the indentation of expanded chunks when backreferences are
   inserted with comment char `#`, which poses a problem in writing and debugging code in programming languages where
   indentation matters a lot, like Python, in literate manner. Noweb also doesn't support completion of partial chunk
   names.  
2. Org-mode: Org-mode has been written in lisp, and is closely tied to the emacs editor; it can be run outside of emacs
   by running emacs in batch mode. It can be easily extended by using pre and post-tangling hooks. It can also run elisp
   and Python blocks and include their results in other blocks. Org-mode makes use of org markup language, for which not
   completely supported by Github and some other popular documentation hosting platforms. Org-mode can not perform
   completion of partial names, definition extension, and smart-indentation.  
3. Jupyter notebooks: Jupyter notebooks provide a literate programming environment for Python. Blocks of code are
   scattered throughout the file; they can be individually run, or sequentially, and their results evaluated; this is
   similar to how individual blocks can be run in Org-mode. The literate programs are stored in Jupyter notebook format,
   which is a JSON file; this natively supported by Github and several text editors. The concept of named codeblocks and
   references thereof, and related concepts does not exist in Jupyter notebooks.  
Annoyed by the lack of conformation to the standard set by Knuth and Levy by developing WEB and CWEB, I embarked on
developing my own literate programming tool which should have the following features:
1. It should make use of a markup language which is readable as it is, in any text-editor or document hosting site.  
2. It should follow the convention of tangling set up Knuth; unnamed blocks of program form the stem of the program;
   definition of blocks can be extended.  
3. It should support name-completion of partial names.  
4. It should not be tied to a specific programming language.  
5. It should support smart indentation.  

Markdown, Restructured Text and AsciiDoc both fit the bill of being readable as it is and being supported by multiple
tools; I chose markdown as it forms a nice subset of other markup languages. Using Pandoc, markdown files can easily be
converted to other markip files without much issue. The same may or may not be true for other markup languages.  

Language specific characteristics can easily be made aware to Tappy by providing them in the configuration line of the
literate program. This config-line must be the first line of the markdown file or else Tappy won't consider it as a
valid literate program. At present, the following variables can be defined in the configuration line:
* `lang`: Language of the program; The same name must provided as the language hint for all the fenced code-blocks which
  define the program, or else they won't be tangled.  
* `extension`: Extension with which the program is to be saved. The name of the tangled-out program will be the same as
  the name of the literate program $+$ the extension which is specified. This has been inspired from the way `tangle`
  and `ctangle` work: they tangle `.web` files and save the entangled code in `.pas` or `.c` files, respectively.  
* `tab-mode`: If the indentation in the final tangled-out code should be in Tabs, set `tab-mode` to `t`; else leave it
  to `f`. By default it is `f`. If tab-mode is false, and the fenced-code-blocks used tabs for indentation, they will be
  expanded to spaces. 
* `tab-width`: Width of a tab. The default value is 4.
* `left-comment-str`: Prefix which starts a comment in the language specified.
* `right-comment-str`: Suffix which starts a comment in the language specified. 
* `backref`: Include backreferences as comments; by default it is set to false. 


## Timeline
In the end it must be mentioned that my previous attempt at developing a literate programming tool resulted in
[litcode](https://github.com/prankapo/litcode): it is a monster which makes use of configuration files and should be
able to tangle and weave literate programs in plain-text, markdown, ReStructured text and LaTeX. Using it made me
realize that instead of working on a Swiss-army knife, it is better to develop a literate programming tool which is
simple and pleasant to use. Then I set all the objectives which have been mentioned above. The primary development of
tappy started after 06th June, 2025. Once I took admission in DIAT, Pune, India for M.Tech in ECE, I further simplified
the tool that I had in my mind and started developing it on paper on 24th August, 2025. By the morning of 25th August it
was completely fleshed out and I started coding it. On the evening of 27th August I started debugging it, and developed
test cases. Majority of the bugs were rectified by the night of 29th August. Trippy, which tests how well a version of
Tappy has performed was developed on 30th and 31st August. This doc was written on the morning of 1st Sept., 2025,
following which I made the first commit of the project.  
