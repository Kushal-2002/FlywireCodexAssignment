# FlyWire Summer Internship Qualification Challenge

## Overview

The goal of this project was to identify conserved neuronal circuit motifs across multiple connectome datasets by finding structurally equivalent local network patterns.

The analysis was performed on the following connectome datasets:

* FAFB
* BANC
* MCNS

Each dataset was represented as a directed graph where neurons correspond to nodes and synaptic connections correspond to directed edges.

---

## Methodology

### 1. Graph Construction

Each CSV edge list was loaded into a directed NetworkX graph.

* Nodes = neurons
* Directed edges = synaptic connections
* Self-loops were removed

---

### 2. Local Neighborhood Extraction

For every neuron, a 1-hop neighborhood subgraph was extracted.

The neighborhood consisted of:

* The neuron itself
* All predecessor neurons
* All successor neurons

This produced a local circuit centered around each neuron.

---

### 3. Neighborhood Signature Generation

To efficiently compare neurons across datasets, a structural signature was computed for each neighborhood.

The signature was defined as:

(in_degree,
out_degree,
neighborhood_node_count,
neighborhood_edge_count,
degree_sequence)

where:

* in_degree = incoming degree of the central neuron
* out_degree = outgoing degree of the central neuron
* neighborhood_node_count = number of nodes in the 1-hop subgraph
* neighborhood_edge_count = number of edges in the 1-hop subgraph
* degree_sequence = sorted degree sequence of the neighborhood graph

These signatures were used as candidate filters for cross-dataset matching.

---

### 4. Candidate Matching

Signature buckets were created independently for FAFB, BANC and MCNS.

A candidate motif was identified whenever the same signature appeared in all three datasets.

The intersection of signature sets produced a collection of candidate conserved motifs.

---

### 5. Graph Isomorphism Verification

Matching signatures alone do not guarantee identical graph structure.

Therefore, every candidate was verified using exact directed graph isomorphism with NetworkX DiGraphMatcher.

A candidate was accepted only if:

* FAFB neighborhood ≅ BANC neighborhood
* FAFB neighborhood ≅ MCNS neighborhood

This step provided exact structural validation of the conserved motif.

---

## Results

The pipeline identified multiple structurally conserved motifs across FAFB, BANC and MCNS.

One prominent motif consisted of:

* 12 neurons
* 13 directed edges

with signature:

(11, 0, 12, 13, (1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 11))

Exact directed graph isomorphism confirmed that this motif is preserved across all three connectomes.

The final matched neuron triplets are provided in network.csv.

---

## Repository Structure

.
├── README.md
├── science.md
├── network.csv
└── source_code/

---

## Reproducibility

1. Place all connectome edge-list CSV files inside the datasets directory.
2. Install dependencies:

pip install pandas networkx

3. Run:

python loader.py

The script will:

* Load connectome graphs
* Generate neighborhood signatures
* Identify shared signatures
* Verify graph isomorphism
* Output matched neuron triplets

---

## Author

Kushal Mukherjee

FlyWire Summer Internship Qualification Challenge Submission
