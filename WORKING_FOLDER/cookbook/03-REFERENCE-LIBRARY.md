<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Recipe 03: Assemble the local reference library

The XNULINUX reference library is a working collection, not a package of redistributed books. Most of the original reading list is available online from authors, foundations, universities or historical archives. Two commercial writing books may need to be purchased or borrowed. None is a mandatory dependency for building the kernel.

## 1. Create the local library

Run from the root of your XNULINUX checkout:

```sh
mkdir -p WORKING_FOLDER/.local/library
git check-ignore WORKING_FOLDER/.local/library/example.pdf
```

The second command should print the path. If it does not, stop and fix the ignore configuration before adding local books. Never force-add this directory. Keep original notices and record the edition actually obtained. Use the filenames below when saving files, or record a different filename in your local index. The examples use readable HTML, PDF or plain text; a different legitimate edition or format is not byte-identical to the original laboratory copy.

## 2. Download or obtain the references

All paths in the filename column are relative to `WORKING_FOLDER/.local/library/`. Open the indicated source in a browser; download its offered file, or save the available article as HTML where permitted. Use authorized copies and respect the applicable local terms. Do not bypass paywalls, DRM or access restrictions. Source pages were researched on December 2, 2026; individual download transfers and local file identities have not been tested.

| Work and edition | Source and acquisition | Suggested local filename |
|---|---|---|
| George Orwell, *Why I Write* (1946) | [The Orwell Foundation: complete online essay](https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/why-i-write/). Save the page for local reading if permitted, or read online. | `orwell-why-i-write.html` |
| Stephen King, *On Writing: A Memoir of the Craft* | [Simon & Schuster](https://www.simonandschuster.com/books/On-Writing/Stephen-King/9781439193631). Purchase or borrow an authorized edition; no verified free full-book download is supplied. | `king-on-writing.pdf` or authorized readable format |
| William Strunk, *The Elements of Style*, original text | [Project Gutenberg, ebook 37134](https://www.gutenberg.org/ebooks/37134). Choose the plain-text UTF-8 or HTML download. Check local public-domain rules; do not confuse this original text with the later Strunk and White editions. | `strunk-elements-of-style.txt` |
| William Zinsser, *On Writing Well* | [Library edition catalog](https://openlibrary.org/books/OL1895590M/On_writing_well). Obtain the sixth edition used by the original library, if available, or record the actual edition borrowed or purchased. No verified authorized free full-book download is supplied. | `zinsser-on-writing-well.pdf` or authorized readable format |
| Sam Williams, revised by Richard Stallman, *Free as in Freedom 2.0* | [Free Software Foundation](https://www.fsf.org/faif). Choose “Digital copy of the book in PDF format”; the source page also links the LaTeX sources. | `faif-2.0.pdf` |
| Richard Stallman, *Free Software, Free Society*, second edition | [GNU PDF](https://www.gnu.org/doc/fsfs-ii-2.pdf); [GNU philosophy collection](https://www.gnu.org/philosophy/) if the PDF is unavailable. The PDF is indexed publicly, but its direct transfer was not verified in this review. | `fsfs-2nd-edition.pdf` |
| Eric S. Raymond, *The Art of Unix Programming* | [Author's online edition](https://www.catb.org/~esr/writings/taoup/html/); [CMU hosted complete HTML](https://linuxclass.heinz.cmu.edu/doc/The-Art-of-Unix-Programming.html). The author's endpoint could not be opened during this review; the CMU copy was indexed. Keep the notices and do not assume permission to redistribute a converted copy. | `art-of-unix-programming.html` |
| Eric S. Raymond, *The Cathedral and the Bazaar* | [Author's writings index](https://www.catb.org/~esr/writings/); [essay archive](https://nakamotoinstitute.org/library/the-cathedral-and-the-bazaar/). The author's endpoint was not accessible during this review. The online essay is not necessarily the complete commercial collection. | `cathedral-bazaar.html` |
| *The Jargon File*, version 3.1.0 (1994) | [Historical archive](https://jargon-file.org/archive/). Select the 3.1.0 row, then Unix gz or DOS Zip. Extract the text with the appropriate archive utility. Do not substitute the latest edition silently. | `jargon-3.1.0.txt` |
| Eric S. Raymond and Rick Moen, *How To Ask Questions The Smart Way* | [Author's FAQ index](https://www.catb.org/esr/faqs/), “How To Ask Smart Questions”; [original article address](https://www.catb.org/~esr/faqs/smart-questions.html). The direct article could not be opened during this review; use the index or an authorized copy. | `smart-questions.html` |
| Dennis M. Ritchie, *The Evolution of the Unix Time-sharing System* | [Bell Labs author archive, full HTML](https://cm-bell-labs.github.io/who/dmr/hist.html); [author index with PDF and PostScript alternatives](https://cm-bell-labs.github.io/who/dmr/index.html). | `ritchie-evolution.html` |
| Rob Pike, *Notes on Programming in C* | [Harvard course reference, full HTML](https://cscie28.dce.harvard.edu/reference/programming/pikestyle.html). | `pike-notes.html` |
| *xv6: A Simple, Unix-like Teaching Operating System*, x86 | [MIT 2018 book archive](https://pdos.csail.mit.edu/6.828/2018/xv6/), select `book-rev11.pdf`; [x86 book sources](https://github.com/mit-pdos/xv6-book). The separately maintained [RISC-V edition](https://github.com/mit-pdos/xv6-riscv-book) is useful but is not an x86 replacement. | `xv6-book.pdf` |

## 3. Record what you have

Maintain a local `WORKING_FOLDER/.local/library/INDEX.md` with title, author, edition, source URL, filename, and access date. Optionally record SHA-256 identities for reproducible citations. Do not put private account details or credentials into the index. If a source is unavailable, mark it missing and use the public original when accessible. Do not invent a quote or claim to have read a missing book.

For PDF text extraction, if your system has Poppler's `pdftotext` installed and local use is permitted, an optional example is:

```sh
pdftotext -layout WORKING_FOLDER/.local/library/fsfs-2nd-edition.pdf \
  WORKING_FOLDER/.local/library/fsfs-2nd-edition.txt
```

Keep the original beside the extract. Label extracts as such and preserve attribution. Do not mistake a conversion for the original source.

## 4. Tell the agent where the library lives

Copy this after initialization:

> The optional local XNULINUX reference library is at WORKING_FOLDER/.local/library/. Read WORKING_FOLDER/project-context/README.md and WORKING_FOLDER/project-context/XNULINUX-LIBRARY-START.md. Inspect the local index if present. Select references relevant to the actual task and apply Adaptive Engineering Mode. Use exact primary source revisions for technical claims. Cite the source and edition you actually consulted. If a reference is missing, use an authorized online source or report the gap. Do not upload, commit or redistribute local books or extracts.

The agent does not need to load every book at startup. The project's own reasoning principles, research guide, authorial voice, actual evidence and qualification rules remain authoritative.

## 5. Keep the library out of Git

Before preparing a contribution, run from the repository root:

```sh
git check-ignore WORKING_FOLDER/.local/library/example.pdf
git ls-files -- WORKING_FOLDER/.local/library/
git diff --cached --name-only
```

The first command should print the ignored path and the second should produce no output. Inspect staged paths before committing. Ignore rules are not a security boundary; never force-add books or private material. If a local copy was already tracked or committed, stop and have the maintainer reconcile the repository before publication. Public reading access does not establish redistribution rights.

See [the public reference catalog](../project-context/README.md) and [publication rules](../PUBLICATION.md).
