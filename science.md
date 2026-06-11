# Cross-Dataset Identification of a Conserved Visual Motion Circuit in Drosophila

## Overview

The objective of this study was to identify conserved neural circuit motifs across multiple Drosophila connectome datasets. Using graph-based neighborhood signatures and directed graph isomorphism analysis, a shared 12-neuron motif was identified in the FAFB, BANC, and MCNS connectomes. The circuit consists primarily of T4c and T5c visual neurons converging onto a central LPC2 neuron, with additional LPi11 and Tlp1 neurons providing local modulation.

---

## Circuit Visualization

**Figure 1. Conserved 12-neuron motif identified in FAFB**

![Network Graph](figures/figure1.png)

The motif contains:

* 5 × T5c neurons
* 4 × T4c neurons
* 1 × LPC2 neuron
* 1 × LPi11 neuron
* 1 × Tlp1 neuron

Most connections converge onto the LPC2 neuron, suggesting that LPC2 acts as the principal integration node of the circuit.

---


![Neuron Mesh](figures/figure2.png)

**Figure 2.** Three-dimensional reconstruction of a representative neuron from the identified circuit in the FAFB connectome, visualized using FlyWire Codex. The morphology illustrates the large-scale spatial organization of neurons participating in the conserved visual motion pathway.

## Neuron Types and Functional Roles

### T4c Neurons

T4c neurons are cholinergic visual neurons that respond selectively to upward motion. They are part of the classical motion-detection pathway of the Drosophila visual system and arborize within lobula plate layer 3.

### T5c Neurons

T5c neurons are also cholinergic and respond selectively to upward motion. While T4 neurons process ON-edge motion signals, T5 neurons process OFF-edge motion signals. Together they provide complementary representations of visual motion.

### LPC2

LPC2 (Lobula Plate Columnar 2) is a visual projection neuron that receives convergent input from motion-sensitive pathways and transmits processed visual information to higher brain regions.

### LPi11

LPi11 is an optic lobe intrinsic neuron predicted to be GABAergic. Its connectivity suggests a possible inhibitory role within the circuit.

### Tlp1

Tlp1 is a trans-lobula plate neuron predicted to be glutamatergic and may contribute local modulation of visual signals.

---

## Biological Interpretation

The identified motif is strongly enriched for neurons associated with visual motion processing. Both T4c and T5c neurons encode upward motion and provide convergent input to LPC2. Because T4 neurons encode ON-edge motion and T5 neurons encode OFF-edge motion, the circuit appears to combine complementary motion representations into a unified downstream signal.

The presence of LPi11 and Tlp1 suggests additional inhibitory and modulatory influences that may refine motion information before transmission.

A simplified interpretation of the circuit is:

T4c (upward motion)
↓
LPC2 (visual projection neuron)
↑
T5c (upward motion)

with LPi11 and Tlp1 providing local modulation.

---

## Hypothesis

The repeated occurrence of this motif across FAFB, BANC, and MCNS suggests that it represents a conserved computational module within the Drosophila visual system. The circuit may function as a motion-integration pathway that combines ON and OFF visual motion signals and relays the resulting information through LPC2 to higher-order visual centers.

The conservation of both topology and neuron classes across independent connectome reconstructions supports the biological relevance of the identified structure.

---

## Methods Summary

For each neuron, a one-hop neighborhood signature was constructed using:

* In-degree
* Out-degree
* Neighborhood size
* Neighborhood edge count
* Sorted degree sequence of the neighborhood

Signatures shared across datasets were grouped into buckets. Candidate matches were then validated using directed graph isomorphism (NetworkX DiGraphMatcher). Only motifs preserving identical connectivity structure across all three datasets were retained.


## Conclusion

A conserved 12-neuron motif was identified across three independent Drosophila connectomes. The motif links T4c and T5c motion-sensitive neurons to the visual projection neuron LPC2 and may represent a conserved visual motion-processing pathway. The preservation of both topology and neuron identities across datasets supports the biological relevance of the discovered circuit.

---

## References

Fischbach KF, Dittrich APM. 1989. The optic lobe of Drosophila melanogaster.

Henning M et al. 2022. Functional characterization of T4/T5 motion pathways in Drosophila.

Scheffer LK et al. 2020. A connectome and analysis of the adult Drosophila central brain.

FlyBase Anatomy Ontology:

* T4c neuron (FBbt:00003734)
* T5c neuron (FBbt:00003739)

FlyWire Codex and Virtual Fly Brain resources.
