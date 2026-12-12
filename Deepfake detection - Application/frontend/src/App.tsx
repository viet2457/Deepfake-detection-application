import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import { HomePage } from './pages/HomePage';
import { AboutPage } from './pages/AboutPage';
import { Fingerprint } from 'lucide-react';

function App() {
    return (
        <Router>
            <div className="min-h-screen bg-slate-50 font-sans text-gray-900 flex flex-col">
                <header className="bg-white shadow-sm sticky top-0 z-50">
                    <div className="container mx-auto px-4 h-16 flex items-center justify-between">
                        <Link to="/" className="flex items-center gap-2 text-blue-700 font-bold text-xl hover:opacity-80 transition-opacity">
                            <Fingerprint size={28} />
                            <span>Deepfake detection</span>
                        </Link>

                        <nav className="flex gap-6 text-sm font-medium text-gray-600">
                            <Link to="/" className="hover:text-blue-600 transition-colors">Analyzer</Link>
                            <Link to="/about" className="hover:text-blue-600 transition-colors">About</Link>
                        </nav>
                    </div>
                </header>

                <main className="flex-grow">
                    <Routes>
                        <Route path="/" element={<HomePage />} />
                        <Route path="/about" element={<AboutPage />} />
                    </Routes>
                </main>

                <footer className="bg-white border-t border-gray-200 mt-auto">
                    <div className="container mx-auto px-4 py-6 text-center text-gray-400 text-sm">
                        © {new Date().getFullYear()} Deepfake Detection Website
                    </div>
                </footer>
            </div>
        </Router>
    );
}

export default App;
