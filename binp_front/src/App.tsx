import { Routes, Route } from "react-router-dom";
import { Button } from "./components/base/buttons/button";

function Inicio() {
  return (
    <main className="p-8 space-y-4">
      <h1 className="text-display-xs font-semibold text-primary">Bodega BinP</h1>
      <Button href="/prestamos">Ver préstamos</Button>
    </main>
  );
}

function Prestamos() {
  return <h1 className="p-8 text-xl text-primary">Préstamos</h1>;
}

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Inicio />} />
      <Route path="/prestamos" element={<Prestamos />} />
    </Routes>
  );
}