"""Downloads the free PDFs into downloads/ and writes BIBLIO.md.

Run: python biblio.py            (skips files already on disk)
     python biblio.py --no-fetch (rewrites BIBLIO.md only)
"""
import io
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).parent
DL = ROOT / "downloads"

# kind: thesis, paper, book, docs, listing.
# pdf: a free PDF URL (or a .zip that holds one); None if the source is not free or is HTML only.
# file: the name in downloads/.
# web: the source is a free web page, not a PDF.
# manual: the host blocks scripts (bot check or 403); download the PDF in a browser and save it as file.
SOURCES = [
    # Theses
    dict(kind="thesis", key="kotok1962",
         cite="Alan Kotok (1962). A Chess Playing Program for the IBM 7090. B.S. thesis, MIT.",
         why="Early mailbox board and plausible-move search, with listings. Found in engine-list.",
         online="https://www.chessprogramming.org/Kotok-McCarthy-Program",
         pdf="https://d1yx3ys82bpsa0.cloudfront.net/chess/a-chess-playing-program-for-the-ibm-7090-computer.kotok-alan.mit.june-1962.062303009.pdf",
         file="kotok-1962-thesis.pdf"),
    dict(kind="thesis", key="berliner1974",
         cite="Hans Berliner (1974). Chess as Problem Solving: The Development of a Tactics Analyzer. PhD thesis, CMU.",
         why="First description of the horizon effect, with example positions.",
         online="https://archive.org/details/DTIC_AD0784881",
         pdf="https://archive.org/download/DTIC_AD0784881/DTIC_AD0784881.pdf",
         file="berliner-1974-phd.pdf"),
    dict(kind="thesis", key="schaeffer1986",
         cite="Jonathan Schaeffer (1986). Experiments in Search and Knowledge. PhD thesis, Waterloo (TR 86-12, Alberta).",
         why="Introduces the history heuristic; tree size against the minimal tree.",
         online="https://www.osti.gov/etdeweb/biblio/6935843", pdf=None),
    dict(kind="thesis", key="hyatt1988",
         cite="Robert Hyatt (1988). A High-Performance Parallel Algorithm to Search Depth-First Game Trees. PhD thesis, UAB.",
         why="Cray Blitz; PVS, EPVS, and DTS parallel search.",
         online="https://www.chessprogramming.org/Robert_Hyatt", pdf=None),
    dict(kind="thesis", key="hsu1990",
         cite="Feng-hsiung Hsu (1990). Large Scale Parallelization of Alpha-Beta Search. PhD thesis, CMU.",
         why="ChipTest and Deep Thought hardware; parallel alpha-beta speedup.",
         online="https://journals.sagepub.com/doi/pdf/10.3233/ICG-1990-13206", pdf=None),
    dict(kind="thesis", key="the1992",
         cite="Eric Thé (1992). An Analysis of Move Ordering on the Efficiency of Alpha-Beta Search. Master's thesis, McGill.",
         why="Move ordering against node counts; Fixafan source in Appendix D. Found in engine-list.",
         online="https://www.chessprogramming.org/Fixafan",
         pdf="https://mcgill.scholaris.ca/server/api/core/bitstreams/dffdebb6-efe9-4b8b-b362-90dce9f26e98/content",
         file="the-1992-masters.pdf", manual=True),
    dict(kind="thesis", key="plaat1996",
         cite="Aske Plaat (1996). Research Re: search & Re-search. PhD thesis, Erasmus University Rotterdam.",
         why="MTD(f), minimal-window search, and minimal-tree figures.",
         online="https://liacs.leidenuniv.nl/~plaata1/publications.html",
         pdf="https://askeplaat.files.wordpress.com/2013/01/thesisg.pdf",
         file="plaat-1996-phd.pdf"),
    dict(kind="thesis", key="breuker1998",
         cite="Dennis Breuker (1998). Memory versus Search in Games. PhD thesis, Maastricht.",
         why="Transposition-table replacement schemes, with node-count graphs.",
         online="https://thesis.dennisbreuker.nl/index.html",
         pdf="https://thesis.dennisbreuker.nl/thesis_pdf.zip",
         file="breuker-1998-phd.pdf"),
    dict(kind="thesis", key="davidtabibi",
         cite="Omid David-Tabibi (c.2009). Genetic Algorithms Based Learning for Evolving Intelligent Organisms. PhD thesis, Bar-Ilan.",
         why="Falcon; evaluation weights tuned by genetic algorithm.",
         online="https://www.nli.org.il/en/dissertations/NNL_ALEPH990039194680205171/NLI", pdf=None),
    dict(kind="thesis", key="lai2015",
         cite="Matthew Lai (2015). Giraffe: Using Deep Reinforcement Learning to Play Chess. MSc thesis, Imperial College.",
         why="A complete engine described in a master's thesis; learned evaluation.",
         online="https://arxiv.org/abs/1509.01549",
         pdf="https://arxiv.org/pdf/1509.01549",
         file="lai-2015-giraffe-msc.pdf"),
    dict(kind="thesis", key="lombardo",
         cite="Martin Lombardo (2024). Feature Set Analysis for Chess NNUE Networks. Licenciatura thesis, Universidad de Buenos Aires (LimboBot).",
         why="A classical engine with NNUE; feature-set figures. Found in engine-list.",
         online="https://github.com/mlomb/cs-master-thesis",
         pdf="https://mlomb.github.io/cs-master-thesis-doc/thesis.pdf",
         file="lombardo-nnue-masters.pdf"),

    # Papers
    dict(kind="paper", key="shannon1950",
         cite="Claude Shannon (1950). Programming a Computer for Playing Chess. Philosophical Magazine 41(314).",
         why="The minimax tree figure, type A/B strategies, and the board as numbers.",
         online="https://doi.org/10.1080/14786445008521796",
         pdf="https://ebiquity.umbc.edu/get/a/publication/1504.pdf",
         file="shannon-1950.pdf"),
    dict(kind="paper", key="zobrist1970",
         cite="Albert Zobrist (1970). A New Hashing Method with Application for Game Playing. TR 88, University of Wisconsin. Reprinted in ICCA Journal 13(2), 1990.",
         why="Zobrist keys: one random number per piece and square, XOR-ed together and updated per move; collision odds.",
         online="https://www.chessprogramming.org/Zobrist_Hashing",
         pdf="https://research.cs.wisc.edu/techreports/1970/TR88.pdf",
         file="zobrist-1970.pdf"),
    dict(kind="paper", key="knuthmoore1975",
         cite="Donald Knuth, Ronald Moore (1975). An Analysis of Alpha-Beta Pruning. Artificial Intelligence 6.",
         why="Node types 1, 2, and 3 of the minimal tree; best-case node count.",
         online="https://www.sciencedirect.com/science/article/pii/0004370275900193",
         pdf="https://kodu.ut.ee/~ahto/eio/2011.07.11/ab.pdf",
         file="knuth-moore-1975.pdf"),
    dict(kind="paper", key="thompson1982",
         cite="Ken Thompson (1982). Computer Chess Strength. Advances in Computer Chess 3.",
         why="Belle self-play: rating against search depth.",
         online="https://www.sciencedirect.com/science/chapter/edited-volume/pii/B9780080268989500085", pdf=None),
    dict(kind="paper", key="marsland1987",
         cite="Tony Marsland (1987). Computer Chess Methods. Encyclopedia of Artificial Intelligence.",
         why="Survey; its Figure 6 compares ID, aspiration, PVS, and TT node counts.",
         online="https://www.researchgate.net/publication/2404258_Computer_Chess_Methods",
         pdf="https://www.researchgate.net/profile/T-Anthony-Marsland-2/publication/2404258_Computer_Chess_Methods/links/0deec53c0d09e4e57e000000/Computer-Chess-Methods.pdf",
         file="marsland-1987.pdf", manual=True),
    dict(kind="paper", key="campbell2002",
         cite="Murray Campbell, A. Joseph Hoane, Feng-hsiung Hsu (2002). Deep Blue. Artificial Intelligence 134.",
         why="Fast/slow evaluation split; table of the 8000 evaluation patterns.",
         online="https://doi.org/10.1016/S0004-3702(01)00129-1",
         pdf="https://www.mimuw.edu.pl/~ewama/si/deepblue.pdf",
         file="campbell-2002-deep-blue.pdf"),
    dict(kind="paper", key="silver2017",
         cite="David Silver et al. (2017). Mastering Chess and Shogi by Self-Play (AlphaZero). arXiv:1712.01815.",
         why="Elo against training steps; opening frequency during training; Elo against thinking time.",
         online="https://arxiv.org/abs/1712.01815",
         pdf="https://arxiv.org/pdf/1712.01815",
         file="silver-2017-alphazero.pdf"),
    dict(kind="paper", key="mcilroyyoung2020",
         cite="Reid McIlroy-Young et al. (2020). Aligning Superhuman AI with Human Behavior: Chess as a Model System (Maia). KDD.",
         why="Move-match accuracy by rating band; fits Pedagog's level ladder.",
         online="https://arxiv.org/abs/2006.01855",
         pdf="https://arxiv.org/pdf/2006.01855",
         file="mcilroy-young-2020-maia.pdf"),

    # Books
    dict(kind="book", key="rustic",
         cite="Marcel Vanthoor. Rustic Chess Engine (online book).",
         why="A tutorial book for one engine, like ours; compare chapter order and figures.",
         online="https://rustic-chess.org/", pdf=None, web=True),
    dict(kind="book", key="toledo2014",
         cite="Oscar Toledo Gutierrez (2014). Toledo Nanochess: The Commented Source Code. Lulu.",
         why="A whole book on one tiny engine's source.",
         online="https://www.lulu.com/shop/oscar-toledo-gutierrez/toledo-nanochess-the-commented-source-code/hardcover/product-21429040.html",
         pdf=None),
    dict(kind="book", key="frey1977",
         cite="Peter Frey, ed. (1977, 2nd ed. 1983). Chess Skill in Man and Machine. Springer.",
         why="Slate and Atkin's Chess 4.5 chapter: the model for most later engines.",
         online="https://archive.org/search?query=chess+skill+in+man+and+machine", pdf=None),
    dict(kind="book", key="levynewborn1991",
         cite="David Levy, Monty Newborn (1991). How Computers Play Chess. Computer Science Press.",
         why="Textbook figures of search trees and board representations.",
         online="https://archive.org/search?query=how+computers+play+chess+levy", pdf=None),
    dict(kind="book", key="heinz2000",
         cite="Ernst Heinz (2000). Scalable Search in Computer Chess. Vieweg.",
         why="Null-move, futility, and razoring measured on DarkThought.",
         online="https://doi.org/10.1007/978-3-322-90178-1", pdf=None),
    dict(kind="book", key="hsu2002",
         cite="Feng-hsiung Hsu (2002). Behind Deep Blue. Princeton University Press.",
         why="History; few technical figures.",
         online="https://press.princeton.edu/books/paperback/9780691118185/behind-deep-blue", pdf=None),

    # Docs and tutorials
    dict(kind="docs", key="cpw",
         cite="Chessprogramming wiki.",
         why="Topic pages and the Publications and People pages: the index to everything else.",
         online="https://www.chessprogramming.org/", pdf=None, web=True),
    dict(kind="docs", key="nnuepytorch",
         cite="Stockfish team. nnue-pytorch docs (nnue.md).",
         why="Many diagrams of the NNUE layers and incremental updates.",
         online="https://github.com/official-stockfish/nnue-pytorch/blob/master/docs/nnue.md", pdf=None, web=True),
    dict(kind="docs", key="moreland",
         cite="Bruce Moreland. Programming Topics (archived).",
         why="Short pages with clear tree diagrams for alpha-beta, PVS, and hashing.",
         online="https://web.archive.org/web/2007/http://www.brucemo.com/compchess/programming/index.htm", pdf=None, web=True),
    dict(kind="docs", key="sunfish",
         cite="Thomas Ahle. Sunfish (111 lines of Python) and its README.",
         why="A minimal engine with 10x12 board; a size point for the size-against-strength figure.",
         online="https://github.com/thomasahle/sunfish", pdf=None, web=True),
    dict(kind="docs", key="tscp",
         cite="Tom Kerrigan. TSCP (Tom Kerrigan's Simple Chess Program).",
         why="The classic teaching engine.",
         online="http://www.tckerrigan.com/Chess/TSCP/", pdf=None, web=True),
    dict(kind="docs", key="vice",
         cite="Bluefever Software. Programming a Chess Engine in C (VICE), video series.",
         why="The most-watched tutorial series; compare its order of topics.",
         online="https://www.youtube.com/results?search_query=bluefever+vice+chess+engine", pdf=None, web=True),

    # Engine listings found in engine-list
    dict(kind="listing", key="chess46",
         cite="David Slate, Larry Atkin. Chess 4.6 source listing. Computer History Museum.",
         why="The source of the Chess 4.5 chapter in Frey. Found in engine-list.",
         online="https://www.computerhistory.org/chess/",
         pdf="http://archive.computerhistory.org/projects/chess/related_materials/software/3-3.Chess_4.6_Sourcecode.102645430/chess_4-6.sourcecode.102645430.pdf",
         file="chess-4.6-source.pdf"),
    dict(kind="listing", key="microchess",
         cite="Peter Jennings (1976). MicroChess source. Computer History Museum.",
         why="A 6502 engine in under 1KB. Found in engine-list.",
         online="https://www.computerhistory.org/chess/",
         pdf="http://archive.computerhistory.org/projects/chess/related_materials/software/4-1.MicroChess_%20Source.1976.JENNINGS/4-1.MicroChess_%20Source.1976.JENNINGS.pdf",
         file="microchess-1976-source.pdf"),
    dict(kind="listing", key="cmu1968",
         cite="Joe Rubenfeld, Bob Walker (1968). CMU Chess Program (Algol).",
         why="Algol listing. Found in engine-list.",
         online="http://www.silogic.com/Athena/G-21/",
         pdf="http://www.silogic.com/Athena/G-21/1968%20CMU%20Chess%20Program%20-%20Algol,%20Joe%20Rubenfeld%20and%20Bob%20Walker.pdf",
         file="cmu-1968-algol.pdf"),
    dict(kind="listing", key="awit",
         cite="Tony Marsland. Awit source (Algol W).",
         why="Listing by the author of Computer Chess Methods. Found in engine-list.",
         online="https://www.chessprogramming.org/Awit",
         pdf="http://web.archive.org/web/2020id_/http://webdocs.cs.ualberta.ca/~tony/Public/Awit-Wita-ComputerChess/AlgolwSupport/awit.pdf",
         file="awit.pdf"),
    dict(kind="listing", key="computerschaak",
         cite="Computerschaak 6800/6502 (Dutch).",
         why="Hobbyist 8-bit engine listings. Found in engine-list.",
         online="http://retro.hansotten.nl/",
         pdf="http://retro.hansotten.nl/uploads/files/Computerschaak-6800-6502_NL.pdf",
         file="computerschaak-6800-6502-nl.pdf"),
]

HEADINGS = {"thesis": "Theses", "paper": "Papers", "book": "Books",
            "docs": "Docs and tutorials", "listing": "Engine listings (from engine-list)"}


def fetch(s):
    dest = DL / s["file"]
    if dest.exists() and dest.stat().st_size > 0:
        return "on disk"
    req = urllib.request.Request(s["pdf"], headers={"User-Agent": "Mozilla/5.0"})
    try:
        data = urllib.request.urlopen(req, timeout=120).read()
    except Exception as e:
        return f"failed: {e}"
    if s["pdf"].endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            pdfs = [n for n in z.namelist() if n.lower().endswith(".pdf")]
            data = z.read(pdfs[0])
    if not data.startswith(b"%PDF"):
        return "failed: not a PDF"
    dest.write_bytes(data)
    return "downloaded"


def write_md():
    out = ["# Chess engine literature", "",
           "Sources to compare with the Pedagog engine book, in the hunt for figures.",
           "\"Disk\" links point to `downloads/` (gitignored). Run `python biblio.py` to fetch them.", ""]
    for kind, heading in HEADINGS.items():
        out += [f"## {heading}", ""]
        for s in (x for x in SOURCES if x["kind"] == kind):
            on_disk = s.get("file") and (DL / s["file"]).exists()
            if on_disk:
                disk = f"[disk](downloads/{s['file']})"
            elif s.get("web"):
                disk = "free web page"
            elif not s.get("pdf"):
                disk = "not free"
            elif s.get("manual"):
                disk = f"[free PDF]({s['pdf']}): save it in a browser as `downloads/{s['file']}`"
            else:
                disk = f"[free PDF]({s['pdf']}): download failed; run `python biblio.py` again"
            out.append(f"- **{s['cite']}**")
            out.append(f"  - Figures: {s['why']}")
            out.append(f"  - {disk} -- [online]({s['online']})")
        out.append("")
    (ROOT / "BIBLIO.md").write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    DL.mkdir(exist_ok=True)
    if "--no-fetch" not in sys.argv:
        for s in SOURCES:
            if s.get("pdf") and not s.get("manual"):
                print(f"{s['key']}: {fetch(s)}")
    write_md()
