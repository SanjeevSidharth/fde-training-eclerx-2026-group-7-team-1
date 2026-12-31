import { render, screen } from "@testing-library/react";
import App from "./App.jsx";
import baseline from "./baseline.json";

test("shows the claim and the measured value for every measure", () => {
  render(<App />);
  for (const row of baseline) {
    const line = screen.getByRole("row", { name: (text) => text.includes(row.measure) });
    expect(line.textContent).toContain(row.claim);
    expect(line.textContent).toContain(row.measured);
  }
});

test("says that the data is synthetic", () => {
  render(<App />);
  expect(screen.getByText(/Synthetic data/)).toBeTruthy();
});
