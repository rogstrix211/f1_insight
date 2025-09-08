export default function Navbar() {
  return (
    <nav className="w-full bg-gray-800 px-6 py-4 shadow-lg flex justify-between">
      <div className="text-2xl font-bold text-red-500">F1 Insight</div>
      <div>
        <a href="/" className="mx-2 text-white hover:text-red-400">Dashboard</a>
        <a href="/analytics" className="mx-2 text-white hover:text-red-400">Analytics</a>
        <a href="/predict" className="mx-2 text-white hover:text-red-400">Predict</a>
      </div>
    </nav>
  );
}