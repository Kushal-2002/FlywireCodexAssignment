import pandas as pd
import networkx as nx
import os
from networkx.algorithms import isomorphism

folder = "datasets"   # your folder name

def save_match_to_csv(
        signature,
        mapping12,
        mapping13,
        filename="flywire_matches.csv"):

    rows = []

    for fafb_node in mapping12:

        rows.append({
            "signature": str(signature),
            "fafb_id": fafb_node,
            "banc_id": mapping12[fafb_node],
            "mcns_id": mapping13[fafb_node]
        })

    df = pd.DataFrame(rows)

    if os.path.exists(filename):
        df.to_csv(
            filename,
            mode="a",
            header=False,
            index=False
        )
    else:
        df.to_csv(
            filename,
            index=False
        )

def get_neighbors(G, node):

    neighbors = set()

    neighbors.update(
        G.predecessors(node)
    )

    neighbors.update(
        G.successors(node)
    )

    return neighbors
def expand_isomorphic_seed(
        graphs,
        fafb_nodes,
        banc_nodes,
        mcns_nodes):

    fafb_graph = graphs[
        "fafb_783_edge_list.csv"
    ]

    banc_graph = graphs[
        "banc_626_edge_list.csv"
    ]

    mcns_graph = graphs[
        "mcns_0.9_edge_list.csv"
    ]

    fafb_set = set(fafb_nodes)
    banc_set = set(banc_nodes)
    mcns_set = set(mcns_nodes)

    growth = 0

    while True:

        added = False

        fafb_frontier = set()

        for node in fafb_set:
            fafb_frontier.update(
                get_neighbors(
                    fafb_graph,
                    node
                )
            )

        banc_frontier = set()

        for node in banc_set:
            banc_frontier.update(
                get_neighbors(
                    banc_graph,
                    node
                )
            )

        mcns_frontier = set()

        for node in mcns_set:
            mcns_frontier.update(
                get_neighbors(
                    mcns_graph,
                    node
                )
            )

        fafb_frontier -= fafb_set
        banc_frontier -= banc_set
        mcns_frontier -= mcns_set

        for f in list(fafb_frontier)[:20]:

            sig_f = neighborhood_signature(
                fafb_graph,
                f
            )

            banc_candidates = []

            for b in banc_frontier:

                if (
                    neighborhood_signature(
                        banc_graph,
                        b
                    ) == sig_f
                ):
                    banc_candidates.append(b)

            mcns_candidates = []

            for m in mcns_frontier:

                if (
                    neighborhood_signature(
                        mcns_graph,
                        m
                    ) == sig_f
                ):
                    mcns_candidates.append(m)

            if (
                len(banc_candidates) == 0
                or
                len(mcns_candidates) == 0
            ):
                continue

            b = banc_candidates[0]
            m = mcns_candidates[0]

            H1 = fafb_graph.subgraph(
                list(fafb_set | {f})
            )

            H2 = banc_graph.subgraph(
                list(banc_set | {b})
            )

            H3 = mcns_graph.subgraph(
                list(mcns_set | {m})
            )

            iso12 = (
                isomorphism.DiGraphMatcher(
                    H1,
                    H2
                ).is_isomorphic()
            )

            iso13 = (
                isomorphism.DiGraphMatcher(
                    H1,
                    H3
                ).is_isomorphic()
            )

            if iso12 and iso13:

                fafb_set.add(f)
                banc_set.add(b)
                mcns_set.add(m)

                growth += 1

                print(
                    "Expanded:",
                    growth,
                    "new size:",
                    len(fafb_set)
                )

                added = True
                break

        if not added:
            break

    print("\nFINAL SIZE")
    print("FAFB:", len(fafb_set))
    print("BANC:", len(banc_set))
    print("MCNS:", len(mcns_set))

    return (
        fafb_set,
        banc_set,
        mcns_set
    )

def verify_isomorphism(
        graphs,
        fafb_buckets,
        banc_buckets,
        mcns_buckets,
        common_signatures):

    count = 0

    for sig in common_signatures:

        fafb_node = fafb_buckets[sig][0]
        banc_node = banc_buckets[sig][0]
        mcns_node = mcns_buckets[sig][0]

        H1 = one_hop_neighborhood_subgraph(
            graphs["fafb_783_edge_list.csv"],
            fafb_node
        )

        H2 = one_hop_neighborhood_subgraph(
            graphs["banc_626_edge_list.csv"],
            banc_node
        )

        H3 = one_hop_neighborhood_subgraph(
            graphs["mcns_0.9_edge_list.csv"],
            mcns_node
        )


        if H1.number_of_nodes() > 30:
            continue

        if H2.number_of_nodes() > 30:
            continue

        if H3.number_of_nodes() > 30:
            continue

        print(
            "\nTesting signature:",
            sig
        )

        print(
            "Sizes:",
            H1.number_of_nodes(),
            H2.number_of_nodes(),
            H3.number_of_nodes()
        )

        if H1.number_of_edges() != H2.number_of_edges():
            continue

        if H1.number_of_edges() != H3.number_of_edges():
            continue

        GM12 = isomorphism.DiGraphMatcher(
            H1,
            H2
        )

        GM13 = isomorphism.DiGraphMatcher(
            H1,
            H3
        )

        iso12 = GM12.is_isomorphic()
        iso13 = GM13.is_isomorphic()

        if iso12 and iso13:

            mapping12 = next(
                GM12.isomorphisms_iter()
            )

            mapping13 = next(
                GM13.isomorphisms_iter()
            )

            if len(mapping12) >= 12:
                save_match_to_csv(
                    sig,
                    mapping12,
                    mapping13,
                    "largest_motif.csv"
                )

            expand_isomorphic_seed(
                graphs,
                list(mapping12.keys()),
                list(mapping12.values()),
                list(mapping13.values())
            )
            print("\n====================")
            print("ISOMORPHIC SIGNATURE FOUND")
            print("====================")

            print("Signature:")
            print(sig)

            print("\nFAFB Seed:")
            print(fafb_node)

            print("BANC Seed:")
            print(banc_node)

            print("MCNS Seed:")
            print(mcns_node)

            print("\nFAFB -> BANC Mapping")
            print(mapping12)

            print("\nFAFB -> MCNS Mapping")
            print(mapping13)

            count += 1

        if count >= 10:
            break

    print(
        "\nTotal Isomorphic Structures Found:",
        count
    )


def one_hop_neighborhood_subgraph(G, node):

    neighborhood_nodes = set()

    neighborhood_nodes.add(node)

    neighborhood_nodes.update(
        G.predecessors(node)
    )

    neighborhood_nodes.update(
        G.successors(node)
    )

    H = G.subgraph(
        neighborhood_nodes
    ).copy()

    return H

def neighborhood_signature(G, node):

    H = one_hop_neighborhood_subgraph(
        G,
        node
    )

    degree_sequence = tuple(
        sorted(
            d
            for _, d in H.degree()
        )
    )

    return (
        G.in_degree(node),
        G.out_degree(node),
        H.number_of_nodes(),
        H.number_of_edges(),
        degree_sequence
    )

def build_signature_buckets(signatures):

    buckets = {}

    for node, sig in signatures.items():

        if sig not in buckets:
            buckets[sig] = []

        buckets[sig].append(node)

    return buckets

def compute_neighborhood_signatures(G):

    signatures = {}

    count = 0

    for node in G.nodes():

        signatures[node] = (
            neighborhood_signature(
                G,
                node
            )
        )

        count += 1

        if count % 10000 == 0:
            print(
                f"Processed {count} neurons..."
            )

    return signatures

def compare_neighborhood_signatures(graphs):

    fafb = "fafb_783_edge_list.csv"
    banc = "banc_626_edge_list.csv"
    mcns = "mcns_0.9_edge_list.csv"

    print("\nComputing FAFB signatures...")
    fafb_sig = compute_neighborhood_signatures(
        graphs[fafb]
    )

    print("\nComputing BANC signatures...")
    banc_sig = compute_neighborhood_signatures(
        graphs[banc]
    )

    print("\nComputing MCNS signatures...")
    mcns_sig = compute_neighborhood_signatures(
        graphs[mcns]
    )

    fafb_buckets = build_signature_buckets(
        fafb_sig
    )

    banc_buckets = build_signature_buckets(
        banc_sig
    )

    mcns_buckets = build_signature_buckets(
        mcns_sig
    )

    common_signatures = (
        set(fafb_buckets.keys())
        &
        set(banc_buckets.keys())
        &
        set(mcns_buckets.keys())
    )

    print(
        "\nCommon Signatures:",
        len(common_signatures)
    )

    verify_isomorphism(
        graphs,
        fafb_buckets,
        banc_buckets,
        mcns_buckets,
        common_signatures
    )

    print("\nSample Matches:\n")

    for sig in list(common_signatures)[:10]:

        print(
            "Signature:",
            sig
        )

        print(
            "FAFB:",
            fafb_buckets[sig][:3]
        )

        print(
            "BANC:",
            banc_buckets[sig][:3]
        )

        print(
            "MCNS:",
            mcns_buckets[sig][:3]
        )

        print()

 
    
   

def graph_stats(G):

    n = G.number_of_nodes()
    m = G.number_of_edges()

    avg_in_degree = sum(dict(G.in_degree()).values()) / n
    avg_out_degree = sum(dict(G.out_degree()).values()) / n

    max_in_degree = max(dict(G.in_degree()).values())
    max_out_degree = max(dict(G.out_degree()).values())

    density = nx.density(G)

    num_wcc = nx.number_weakly_connected_components(G)

    largest_wcc = max(
        nx.weakly_connected_components(G),
        key=len
    )

    largest_wcc_size = len(largest_wcc)

    return {
        "nodes": n,
        "edges": m,
        "avg_in_degree": avg_in_degree,
        "avg_out_degree": avg_out_degree,
        "max_in_degree": max_in_degree,
        "max_out_degree": max_out_degree,
        "density": density,
        "num_wcc": num_wcc,
        "largest_wcc_size": largest_wcc_size
    }

def print_graph_statistics(graphs):

    print("\n========== GRAPH STATISTICS ==========\n")

    for name, G in graphs.items():

        stats = graph_stats(G)

        print(f"\n{name}")

        print(
            f"Nodes                : {stats['nodes']}"
        )

        print(
            f"Edges                : {stats['edges']}"
        )

        print(
            f"Average In Degree    : "
            f"{stats['avg_in_degree']:.2f}"
        )

        print(
            f"Average Out Degree   : "
            f"{stats['avg_out_degree']:.2f}"
        )

        print(
            f"Maximum In Degree    : "
            f"{stats['max_in_degree']}"
        )

        print(
            f"Maximum Out Degree   : "
            f"{stats['max_out_degree']}"
        )

        print(
            f"Density              : "
            f"{stats['density']:.8f}"
        )

        print(
            f"Weakly Connected Components : "
            f"{stats['num_wcc']}"
        )

        print(
            f"Largest WCC Size     : "
            f"{stats['largest_wcc_size']}"
        )

def load_files(folder):
    graphs={}
    for file in os.listdir(folder):
        if file.endswith(".csv"):
            path = os.path.join(folder, file)

            df = pd.read_csv(path)

            print(f"\n{file}")
            print(df.head())

            source_col = df.columns[0]
            target_col = df.columns[1]

            G = nx.from_pandas_edgelist(
                df,
                source=source_col,
                target=target_col,
                create_using=nx.DiGraph()
            )

            G.remove_edges_from(nx.selfloop_edges(G))

            graphs[file] = G

            print("Nodes:", G.number_of_nodes())
            print("Edges:", G.number_of_edges())
    return graphs



def main():

    graphs = load_files(folder)

    compare_neighborhood_signatures(graphs)

if __name__ == "__main__":
    main()