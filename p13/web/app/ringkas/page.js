"use client";
import { useRef, useState } from "react";

export default function HalamanRingkas() {
  const [teks, setTeks] = useState("");
  const [memuat, setMemuat] = useState(false);
  const [hasil, setHasil] = useState("");
  const [poin, setPoin] = useState([]);
  const [keyakinan, setKeyakinan] = useState(null);
  const [galat, setGalat] = useState("");
  const abortRef = useRef(null);

  async function kirim(e) {
    e.preventDefault();
    setGalat("");
    setMemuat(true);
    const controller = new AbortController();
    abortRef.current = controller;

    try {
      const res = await fetch("http://127.0.0.1:8000/ringkas", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: controller.signal,
      });
      if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        throw new Error(err.detail ? JSON.stringify(err.detail) : `Gagal (status ${res.status})`);
      }
      const data = await res.json();
      setHasil(data.ringkasan);
      setPoin(data.poin_utama || []);
      setKeyakinan(data.keyakinan);
    } catch (err) {
      if (err.name === "AbortError") {
        setGalat("Permintaan dibatalkan oleh pengguna.");
      } else {
        setGalat("Gagal menghubungi server AI. Pastikan server FastAPI menyala.");
      }
    } finally {
      setMemuat(false);
      abortRef.current = null;
    }
  }

  function batal() {
    abortRef.current?.abort();
  }

  return (
    <main style={{ maxWidth: 640, margin: "2rem auto", fontFamily: "sans-serif" }}>
      <h1>Peringkas Teks AI</h1>
      <form onSubmit={kirim}>
        <textarea
          rows={5}
          style={{ width: "100%", padding: 8 }}
          placeholder="Masukkan teks minimal 30 karakter..."
          value={teks}
          onChange={(e) => setTeks(e.target.value)}
        />
        <div style={{ marginTop: 8, display: "flex", gap: 8 }}>
          <button type="submit" disabled={memuat}>
            {memuat ? "Sedang meringkas..." : "Ringkas"}
          </button>
          {memuat && (
            <button type="button" onClick={batal}>
              Batal
            </button>
          )}
        </div>
      </form>

      {galat && <p style={{ color: "crimson", marginTop: 12 }}>{galat}</p>}

      {hasil && (
        <section style={{ marginTop: 16, padding: 12, border: "1px solid #ccc" }}>
          <span style={{ fontSize: 12, background: "#eee", padding: "2px 6px" }}>
            Dibuat oleh AI (keyakinan: {Math.round((keyakinan ?? 0) * 100)}%) — periksa sebelum digunakan
          </span>
          <label style={{ display: "block", marginTop: 8 }}>Hasil Ringkasan (bisa diedit):</label>
          <textarea
            rows={4}
            style={{ width: "100%", padding: 8, marginTop: 4 }}
            value={hasil}
            onChange={(e) => setHasil(e.target.value)}
          />
          {poin.length > 0 && (
            <ul>
              {poin.map((p, i) => <li key={i}>{p}</li>)}
            </ul>
          )}
        </section>
      )}
    </main>
  );
}