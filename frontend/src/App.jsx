import baseline from "./baseline.json";

// Sprint 1 skeleton: shows the measured baseline. The analyst screens start in Sprint 2.
export default function App({ rows = baseline }) {
  return (
    <main style={{ fontFamily: "system-ui, sans-serif", maxWidth: 640, margin: "2rem auto" }}>
      <h1>Settlement Desk Copilot</h1>
      <p>Synthetic data. The client's claim next to what we measured.</p>
      <table>
        <thead>
          <tr>
            <th scope="col">Measure</th>
            <th scope="col">Claim</th>
            <th scope="col">Measured</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => (
            <tr key={row.measure}>
              <th scope="row">{row.measure}</th>
              <td>{row.claim}</td>
              <td>{row.measured}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </main>
  );
}
