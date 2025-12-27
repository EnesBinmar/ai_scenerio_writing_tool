import React from 'react';
import { Clapperboard, Settings, HelpCircle, Home } from 'lucide-react';

const Header = ({ scenarioTitle, onHome }) => {
  return (
    <header className="flex items-center justify-between px-6 py-4 bg-scenario-dark/80 backdrop-blur-md border-b border-scenario-light/30">
      {/* Logo & Title */}
      <div className="flex items-center gap-4">
        <button 
          onClick={onHome}
          className="flex items-center gap-3 hover:opacity-80 transition-opacity"
        >
          <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-scenario-accent to-scenario-gold flex items-center justify-center">
            <Clapperboard className="w-6 h-6 text-white" />
          </div>
          <div>
            <h1 className="text-lg font-bold text-white">Senaryo Yazım Aracı</h1>
            {scenarioTitle && (
              <p className="text-xs text-scenario-gold">{scenarioTitle}</p>
            )}
          </div>
        </button>
      </div>

      {/* Navigation */}
      <nav className="flex items-center gap-2">
        <button 
          onClick={onHome}
          className="p-2 rounded-lg hover:bg-scenario-light/30 transition-all"
          title="Ana Sayfa"
        >
          <Home className="w-5 h-5 text-gray-400 hover:text-white" />
        </button>
        <button className="p-2 rounded-lg hover:bg-scenario-light/30 transition-all" title="Ayarlar">
          <Settings className="w-5 h-5 text-gray-400 hover:text-white" />
        </button>
        <button className="p-2 rounded-lg hover:bg-scenario-light/30 transition-all" title="Yardım">
          <HelpCircle className="w-5 h-5 text-gray-400 hover:text-white" />
        </button>
      </nav>
    </header>
  );
};

export default Header;
