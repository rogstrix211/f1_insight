import Navbar from '../components/Navbar';

export default function Home() {
  return (
    <>
      <Navbar />
      <main className="flex flex-col items-center justify-center min-h-screen bg-gray-900 text-white">
        <h1 className="text-4xl font-bold">F1 Insight</h1>
        <p className="mt-4 text-xl">Advanced Formula One Analytics Platform</p>
        {/* Advanced dashboard widgets/components go here */}
      </main>
    </>
  );
}