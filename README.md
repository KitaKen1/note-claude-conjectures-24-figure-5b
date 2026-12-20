# [Note on Claude Conjectures #24] What the RNA junctions in Figure 5b show

- **Target source** — Anthropic, [*A marine kinetoplastid may build some mitochondrial mRNAs from overlapping guide RNA templates rather than from genes*](https://conjectures.claude.com/genome-gazing/24), 17 December 2026, and Yoon et al., [*Scaling agentic discovery reveals anomalous biological phenomena*](https://assets.claude.com/2f8597c2309bb90e3d0ff585508583bc4a045f3b.pdf#page=15), pp. 13–14, 17, 38–39 and 50.
- **Focus of this report** — How the technical paper and the web report differ in their interpretation of the RNA junctions in Figure 5b.

In [*Claude Conjectures*, Genome Gazing #24](https://conjectures.claude.com/genome-gazing/24), Anthropic proposes that a marine protist, strain 10D, may use short guide RNAs as templates to build most of the coding sequence of at least six mitochondrial mRNAs. In a sister species, the authors found that RNA junctions cluster at predicted guide boundaries ([Figure 5b](https://assets.claude.com/2f8597c2309bb90e3d0ff585508583bc4a045f3b.pdf#page=18)).

**This GitHub repository points out that the technical paper describes Figure 5b as capturing mRNA assembly in progress, while the web report acknowledges that conventional RNA editing could also cut or pause at guide boundaries.**

[![In the sister species, 112 of 164 junctions fell at guide boundaries. Left, the web report allows both stepwise assembly and conventional editing at these boundaries. Right, the technical paper interprets the partial RNAs as snapshots of assembly in progress.](figure-5b-comparison.svg)](figure-5b-comparison.svg#full)

| Possible explanation | [Technical paper (p. 14)](https://assets.claude.com/2f8597c2309bb90e3d0ff585508583bc4a045f3b.pdf#page=15) | [Web report (Fig. 5)](https://conjectures.claude.com/genome-gazing/24#b-ev-joints) |
|---|---|---|
| **Stepwise assembly** | “capturing the assembly in progress” | Possible. |
| **Conventional RNA editing** | Not discussed in this passage. | Also possible. |

## 1. Background and this repository’s observation

### Background

In trypanosome mitochondria, short guide RNAs tell the cell where to insert or delete the letter U in an existing RNA ([Adler and Hajduk, 1997](https://pubmed.ncbi.nlm.nih.gov/9271415/)).

In [*Claude Conjectures*, Genome Gazing #24](https://conjectures.claude.com/genome-gazing/24), Anthropic suggests that strain 10D, a marine relative of trypanosomes, may build mRNA one stretch at a time using guide RNAs as templates for **all four letters**.

### How Anthropic tested the idea

Anthropic reanalyzed published DNA and RNA sequences. The figure numbers below refer to the web report.

- **Matching guides to mRNAs** ([Fig. 2](https://conjectures.claude.com/genome-gazing/24#b-ev-guides)). The team compared six mitochondrial mRNAs from cultured 10D with guide sequences encoded in seawater DNA from its wild lineage. A chain of 210 overlapping guide sequences matched the *cox1* mRNA at 97.8% of the positions compared. The guides could carry much of the information needed to build the mRNA.
- **Searching for the source genes** ([Fig. 3](https://conjectures.claude.com/genome-gazing/24#b-ev-absence)). The team searched about 940 million seawater DNA reads for two possible sources of the six mRNAs. They found neither ordinary genes nor versions missing the U letters that editing would add, though sequencing could have missed either form.
- **Checking for conventional editing** ([Fig. 4](https://conjectures.claude.com/genome-gazing/24#b-ev-transcripts)). Cultured 10D produced at least 225 guide RNAs. The team then searched RNA from 10D and a sister species for partially edited molecules with stretches still missing U letters. None met that criterion, weakening the case for conventional editing.
- **Locating the junctions** ([Fig. 5](https://conjectures.claude.com/genome-gazing/24#b-ev-joints)). If an mRNA grows one guide at a time, its front segment (the leader) should join the coding sequence where the last guide left off. The team mapped each guide’s matching region onto the finished mRNA and checked whether the junctions in the RNA reads lined up with the 3′ ends of those regions.
- **Testing which letters guides could supply** ([Fig. 6b](https://conjectures.claude.com/genome-gazing/24#b-ev-x4)). In two related species from coral and soil samples, the team compared extra letters on shortened mRNAs with the predicted guide sequences. Matches at **12 of 13 sites** included A, C and G, suggesting that guides could supply more than U. Copying artifacts during sequencing preparation could explain some matches.

### This repository’s observation — the web report and technical paper draw different conclusions from Fig. 5b

[Figure 5b](https://conjectures.claude.com/genome-gazing/24#b-ev-joints) shows that RNA junctions fell at predicted guide boundaries more often than expected by chance. In 10D’s sister species, **112 of 164 junctions** matched, versus 41–55 expected. In pooled culture and wild samples of 10D’s species, **13 of 15 sites** matched, versus 5.6 expected.

The [web report](https://conjectures.claude.com/genome-gazing/24#b-ev-joints) says the clustering in the sister species fits assembly one guide at a time. It also notes that conventional RNA editing could cut or pause at the same boundaries.

The [technical paper (p. 14)](https://assets.claude.com/2f8597c2309bb90e3d0ff585508583bc4a045f3b.pdf#page=15) goes further, describing the partial RNAs as “capturing the assembly in progress.”

## 2. How this observation changes the interpretation

The results in Figure 5b show that RNA junctions occur at predicted guide boundaries more often than expected by chance. Because conventional RNA editing could also cut or pause at those boundaries, the junction positions alone cannot tell us whether the RNAs were growing.

**The web report’s wording may therefore be a better fit for Figure 5b than the wording in the technical paper.**

[![In the sister species, 112 of 164 junctions fell at guide boundaries. Left, the web report allows both stepwise assembly and conventional editing at these boundaries. Right, the technical paper interprets the partial RNAs as snapshots of assembly in progress.](figure-5b-comparison.svg)](figure-5b-comparison.svg#full)

## AI disclosure

Kenta Kitamura ([KitaKen1](https://github.com/KitaKen1) on GitHub) prepared this report with assistance from a large language model (LLM).

## Appendix A. Feedback to Anthropic

*Submitted to Anthropic on 20 December 2026.*

> About Claude Conjectures #24<br>
> Web report: https://conjectures.claude.com/genome-gazing/24#b-ev-joints<br>
> Technical paper (Yoon et al., p. 14): https://assets.claude.com/2f8597c2309bb90e3d0ff585508583bc4a045f3b.pdf#page=15
>
> I’m writing to highlight a difference in how the web report and the technical paper interpret Figure 5b.
>
> Figure 5b shows that in 10D’s sister species, 112 of 164 junctions between the leader and the coding sequence fell at predicted guide boundaries, compared with 41–55 expected by chance.
>
> The web report says this pattern fits stepwise assembly. It also notes that conventional RNA editing could cut or pause at the same boundaries.
>
> The technical paper goes further. On p. 14, the authors describe the partial RNAs as “capturing the assembly in progress.”
>
> The junction positions alone cannot tell us whether the RNAs were growing. The web report’s more cautious interpretation may therefore be a better fit for Figure 5b. Please consider describing the pattern on p. 14 as “consistent with stepwise assembly.”
>
> I’ve posted a more detailed explanation in the repository below.
>
> GitHub: https://github.com/KitaKen1/note-claude-conjectures-24-figure-5b

## Appendix B. Related work and scope

- [Maslov and Simpson (1992)](https://pubmed.ncbi.nlm.nih.gov/1379519/) describe how successive guides can direct conventional editing. The order of guide use alone does not identify how the coding sequence was supplied.
- [Simpson et al. (2016), Figures 3–4 and Methods](https://rnajournal.cshlp.org/content/22/5/677.full) distinguish editing stops from regions of irregular editing. Their main alignment analysis filters changes in the non-U backbone. It cannot be assumed to count the leader joins in #24.
- [Simpson et al. (2017), Figure 4](https://doi.org/10.1093/nar/gkx458) report enhanced pausing near guide boundaries under conditions that affect guide use. A pause within a precursor and a leader directly joined to an internal coding position are different observations.
- [Kable et al. (1996)](https://pubmed.ncbi.nlm.nih.gov/8703045/) discuss whether a different class of joined RNAs lies on a productive editing pathway. This illustrates the distinction between identifying a molecule and establishing its fate.

## History of this repository

- **19 December 2026** — Prepared this note on the initial release of [Genome Gazing #24](https://conjectures.claude.com/genome-gazing/24).
- **20 December 2026** — Published this note on GitHub ([Wayback Machine snapshot of this repository](https://web.archive.org/web/20261220023505/https://github.com/KitaKen1/note-claude-conjectures-24-figure-5b)).
- **20 December 2026** — Archived Anthropic’s [Genome Gazing #24](https://conjectures.claude.com/genome-gazing/24) to preserve the results and limitations reported for Figure 5b ([Wayback Machine snapshot of the original report](https://web.archive.org/web/20261220023620/https://conjectures.claude.com/genome-gazing/24)).
- **20 December 2026** — Submitted [feedback](#appendix-a-feedback-to-anthropic) to Anthropic on [Genome Gazing #24](https://conjectures.claude.com/genome-gazing/24#b-ev-joints).
