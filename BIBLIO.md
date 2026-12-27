# Chess engine literature

Sources to compare with the Pedagog engine book, in the hunt for figures.
"Disk" links point to `downloads/` (gitignored). Run `python biblio.py` to fetch them.

## Theses

- **Alan Kotok (1962). A Chess Playing Program for the IBM 7090. B.S. thesis, MIT.**
  - Figures: Early mailbox board and plausible-move search, with listings. Found in engine-list.
  - [disk](downloads/kotok-1962-thesis.pdf) -- [online](https://www.chessprogramming.org/Kotok-McCarthy-Program)
- **Hans Berliner (1974). Chess as Problem Solving: The Development of a Tactics Analyzer. PhD thesis, CMU.**
  - Figures: First description of the horizon effect, with example positions.
  - [disk](downloads/berliner-1974-phd.pdf) -- [online](https://archive.org/details/DTIC_AD0784881)
- **Jonathan Schaeffer (1986). Experiments in Search and Knowledge. PhD thesis, Waterloo (TR 86-12, Alberta).**
  - Figures: Introduces the history heuristic; tree size against the minimal tree.
  - not free -- [online](https://www.osti.gov/etdeweb/biblio/6935843)
- **Robert Hyatt (1988). A High-Performance Parallel Algorithm to Search Depth-First Game Trees. PhD thesis, UAB.**
  - Figures: Cray Blitz; PVS, EPVS, and DTS parallel search.
  - not free -- [online](https://www.chessprogramming.org/Robert_Hyatt)
- **Feng-hsiung Hsu (1990). Large Scale Parallelization of Alpha-Beta Search. PhD thesis, CMU.**
  - Figures: ChipTest and Deep Thought hardware; parallel alpha-beta speedup.
  - not free -- [online](https://journals.sagepub.com/doi/pdf/10.3233/ICG-1990-13206)
- **Eric Thé (1992). An Analysis of Move Ordering on the Efficiency of Alpha-Beta Search. Master's thesis, McGill.**
  - Figures: Move ordering against node counts; Fixafan source in Appendix D. Found in engine-list.
  - [free PDF](https://mcgill.scholaris.ca/server/api/core/bitstreams/dffdebb6-efe9-4b8b-b362-90dce9f26e98/content): save it in a browser as `downloads/the-1992-masters.pdf` -- [online](https://www.chessprogramming.org/Fixafan)
- **Aske Plaat (1996). Research Re: search & Re-search. PhD thesis, Erasmus University Rotterdam.**
  - Figures: MTD(f), minimal-window search, and minimal-tree figures.
  - [disk](downloads/plaat-1996-phd.pdf) -- [online](https://liacs.leidenuniv.nl/~plaata1/publications.html)
- **Dennis Breuker (1998). Memory versus Search in Games. PhD thesis, Maastricht.**
  - Figures: Transposition-table replacement schemes, with node-count graphs.
  - [disk](downloads/breuker-1998-phd.pdf) -- [online](https://thesis.dennisbreuker.nl/index.html)
- **Omid David-Tabibi (c.2009). Genetic Algorithms Based Learning for Evolving Intelligent Organisms. PhD thesis, Bar-Ilan.**
  - Figures: Falcon; evaluation weights tuned by genetic algorithm.
  - not free -- [online](https://www.nli.org.il/en/dissertations/NNL_ALEPH990039194680205171/NLI)
- **Matthew Lai (2015). Giraffe: Using Deep Reinforcement Learning to Play Chess. MSc thesis, Imperial College.**
  - Figures: A complete engine described in a master's thesis; learned evaluation.
  - [disk](downloads/lai-2015-giraffe-msc.pdf) -- [online](https://arxiv.org/abs/1509.01549)
- **Martin Lombardo (2024). Feature Set Analysis for Chess NNUE Networks. Licenciatura thesis, Universidad de Buenos Aires (LimboBot).**
  - Figures: A classical engine with NNUE; feature-set figures. Found in engine-list.
  - [disk](downloads/lombardo-nnue-masters.pdf) -- [online](https://github.com/mlomb/cs-master-thesis)

## Papers

- **Claude Shannon (1950). Programming a Computer for Playing Chess. Philosophical Magazine 41(314).**
  - Figures: The minimax tree figure, type A/B strategies, and the board as numbers.
  - [disk](downloads/shannon-1950.pdf) -- [online](https://doi.org/10.1080/14786445008521796)
- **Albert Zobrist (1970). A New Hashing Method with Application for Game Playing. TR 88, University of Wisconsin. Reprinted in ICCA Journal 13(2), 1990.**
  - Figures: Zobrist keys: one random number per piece and square, XOR-ed together and updated per move; collision odds.
  - [disk](downloads/zobrist-1970.pdf) -- [online](https://www.chessprogramming.org/Zobrist_Hashing)
- **Donald Knuth, Ronald Moore (1975). An Analysis of Alpha-Beta Pruning. Artificial Intelligence 6.**
  - Figures: Node types 1, 2, and 3 of the minimal tree; best-case node count.
  - [disk](downloads/knuth-moore-1975.pdf) -- [online](https://www.sciencedirect.com/science/article/pii/0004370275900193)
- **Ken Thompson (1982). Computer Chess Strength. Advances in Computer Chess 3.**
  - Figures: Belle self-play: rating against search depth.
  - not free -- [online](https://www.sciencedirect.com/science/chapter/edited-volume/pii/B9780080268989500085)
- **Tony Marsland (1987). Computer Chess Methods. Encyclopedia of Artificial Intelligence.**
  - Figures: Survey; its Figure 6 compares ID, aspiration, PVS, and TT node counts.
  - [free PDF](https://www.researchgate.net/profile/T-Anthony-Marsland-2/publication/2404258_Computer_Chess_Methods/links/0deec53c0d09e4e57e000000/Computer-Chess-Methods.pdf): save it in a browser as `downloads/marsland-1987.pdf` -- [online](https://www.researchgate.net/publication/2404258_Computer_Chess_Methods)
- **Murray Campbell, A. Joseph Hoane, Feng-hsiung Hsu (2002). Deep Blue. Artificial Intelligence 134.**
  - Figures: Fast/slow evaluation split; table of the 8000 evaluation patterns.
  - [disk](downloads/campbell-2002-deep-blue.pdf) -- [online](https://doi.org/10.1016/S0004-3702(01)00129-1)
- **David Silver et al. (2017). Mastering Chess and Shogi by Self-Play (AlphaZero). arXiv:1712.01815.**
  - Figures: Elo against training steps; opening frequency during training; Elo against thinking time.
  - [disk](downloads/silver-2017-alphazero.pdf) -- [online](https://arxiv.org/abs/1712.01815)
- **Reid McIlroy-Young et al. (2020). Aligning Superhuman AI with Human Behavior: Chess as a Model System (Maia). KDD.**
  - Figures: Move-match accuracy by rating band; fits Pedagog's level ladder.
  - [disk](downloads/mcilroy-young-2020-maia.pdf) -- [online](https://arxiv.org/abs/2006.01855)

## Books

- **Marcel Vanthoor. Rustic Chess Engine (online book).**
  - Figures: A tutorial book for one engine, like ours; compare chapter order and figures.
  - free web page -- [online](https://rustic-chess.org/)
- **Oscar Toledo Gutierrez (2014). Toledo Nanochess: The Commented Source Code. Lulu.**
  - Figures: A whole book on one tiny engine's source.
  - not free -- [online](https://www.lulu.com/shop/oscar-toledo-gutierrez/toledo-nanochess-the-commented-source-code/hardcover/product-21429040.html)
- **Peter Frey, ed. (1977, 2nd ed. 1983). Chess Skill in Man and Machine. Springer.**
  - Figures: Slate and Atkin's Chess 4.5 chapter: the model for most later engines.
  - not free -- [online](https://archive.org/search?query=chess+skill+in+man+and+machine)
- **David Levy, Monty Newborn (1991). How Computers Play Chess. Computer Science Press.**
  - Figures: Textbook figures of search trees and board representations.
  - not free -- [online](https://archive.org/search?query=how+computers+play+chess+levy)
- **Ernst Heinz (2000). Scalable Search in Computer Chess. Vieweg.**
  - Figures: Null-move, futility, and razoring measured on DarkThought.
  - not free -- [online](https://doi.org/10.1007/978-3-322-90178-1)
- **Feng-hsiung Hsu (2002). Behind Deep Blue. Princeton University Press.**
  - Figures: History; few technical figures.
  - not free -- [online](https://press.princeton.edu/books/paperback/9780691118185/behind-deep-blue)

## Docs and tutorials

- **Chessprogramming wiki.**
  - Figures: Topic pages and the Publications and People pages: the index to everything else.
  - free web page -- [online](https://www.chessprogramming.org/)
- **Stockfish team. nnue-pytorch docs (nnue.md).**
  - Figures: Many diagrams of the NNUE layers and incremental updates.
  - free web page -- [online](https://github.com/official-stockfish/nnue-pytorch/blob/master/docs/nnue.md)
- **Bruce Moreland. Programming Topics (archived).**
  - Figures: Short pages with clear tree diagrams for alpha-beta, PVS, and hashing.
  - free web page -- [online](https://web.archive.org/web/2007/http://www.brucemo.com/compchess/programming/index.htm)
- **Thomas Ahle. Sunfish (111 lines of Python) and its README.**
  - Figures: A minimal engine with 10x12 board; a size point for the size-against-strength figure.
  - free web page -- [online](https://github.com/thomasahle/sunfish)
- **Tom Kerrigan. TSCP (Tom Kerrigan's Simple Chess Program).**
  - Figures: The classic teaching engine.
  - free web page -- [online](http://www.tckerrigan.com/Chess/TSCP/)
- **Bluefever Software. Programming a Chess Engine in C (VICE), video series.**
  - Figures: The most-watched tutorial series; compare its order of topics.
  - free web page -- [online](https://www.youtube.com/results?search_query=bluefever+vice+chess+engine)

## Engine listings (from engine-list)

- **David Slate, Larry Atkin. Chess 4.6 source listing. Computer History Museum.**
  - Figures: The source of the Chess 4.5 chapter in Frey. Found in engine-list.
  - [disk](downloads/chess-4.6-source.pdf) -- [online](https://www.computerhistory.org/chess/)
- **Peter Jennings (1976). MicroChess source. Computer History Museum.**
  - Figures: A 6502 engine in under 1KB. Found in engine-list.
  - [disk](downloads/microchess-1976-source.pdf) -- [online](https://www.computerhistory.org/chess/)
- **Joe Rubenfeld, Bob Walker (1968). CMU Chess Program (Algol).**
  - Figures: Algol listing. Found in engine-list.
  - [disk](downloads/cmu-1968-algol.pdf) -- [online](http://www.silogic.com/Athena/G-21/)
- **Tony Marsland. Awit source (Algol W).**
  - Figures: Listing by the author of Computer Chess Methods. Found in engine-list.
  - [disk](downloads/awit.pdf) -- [online](https://www.chessprogramming.org/Awit)
- **Computerschaak 6800/6502 (Dutch).**
  - Figures: Hobbyist 8-bit engine listings. Found in engine-list.
  - [disk](downloads/computerschaak-6800-6502-nl.pdf) -- [online](http://retro.hansotten.nl/)
