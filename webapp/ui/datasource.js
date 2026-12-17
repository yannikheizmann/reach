/**
 * ui/datasource — DataSource: embedded / fetched GraphData.
 * Reads the embedded graph-data module, falling back to the served
 * data/graph.json.
 */
export const DataSource = {
  meta: { name: "embedded", kind: "DataSource" },

  async load() {
    if (typeof window !== "undefined" && window.GRAPH_DATA)
      return window.GRAPH_DATA;
    const res = await fetch("data/graph.json");
    if (!res.ok)
      throw new Error(
        "No graph data found. Run:  python3 crawler.py <project> " +
        "-o <this webapp dir>  (see README)");
    return res.json();
  },
};
