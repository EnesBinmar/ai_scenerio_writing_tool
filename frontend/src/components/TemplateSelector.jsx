import React from 'react';
import { Film, Drama, Laugh, AlertTriangle, Check } from 'lucide-react';

const genreIcons = {
  'Drama': Drama,
  'Komedi': Laugh,
  'Gerilim': AlertTriangle,
};

const TemplateSelector = ({ templates, onSelect, selectedId }) => {
  return (
    <div className="min-h-screen flex items-center justify-center p-8">
      <div className="max-w-4xl w-full">
        {/* Header */}
        <div className="text-center mb-12 animate-fade-in-up">
          <div className="flex items-center justify-center gap-3 mb-4">
            <Film className="w-12 h-12 text-scenario-accent" />
            <h1 className="text-4xl font-bold text-white">Senaryo Yazım Aracı</h1>
          </div>
          <p className="text-gray-400 text-lg">
            LLM destekli akıllı senaryo yazım asistanınız
          </p>
        </div>

        {/* Template Selection */}
        <div className="mb-8 animate-fade-in-up" style={{ animationDelay: '0.1s' }}>
          <h2 className="text-xl font-semibold text-scenario-gold mb-4 text-center">
            Bir Şablon Seçin
          </h2>
        </div>

        {/* Template Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {templates.map((template, index) => {
            const Icon = genreIcons[template.genre] || Film;
            const isSelected = selectedId === template.id;

            return (
              <button
                key={template.id}
                onClick={() => onSelect(template)}
                className={`relative group p-6 rounded-2xl border-2 transition-all duration-300 text-left animate-fade-in-up ${
                  isSelected
                    ? 'border-scenario-accent bg-scenario-accent/20 glow'
                    : 'border-scenario-light/30 bg-scenario-medium/40 hover:border-scenario-gold/50 hover:bg-scenario-medium/60'
                }`}
                style={{ animationDelay: `${0.2 + index * 0.1}s` }}
              >
                {isSelected && (
                  <div className="absolute top-3 right-3">
                    <Check className="w-6 h-6 text-scenario-accent" />
                  </div>
                )}

                <div className={`w-14 h-14 rounded-xl flex items-center justify-center mb-4 ${
                  isSelected ? 'bg-scenario-accent/30' : 'bg-scenario-light/30 group-hover:bg-scenario-gold/20'
                }`}>
                  <Icon className={`w-7 h-7 ${isSelected ? 'text-scenario-accent' : 'text-scenario-gold'}`} />
                </div>

                <h3 className="text-lg font-bold text-white mb-2">
                  {template.title}
                </h3>

                <p className="text-sm text-gray-400 mb-3">
                  Tür: <span className="text-scenario-gold">{template.genre}</span>
                </p>

                <p className="text-sm text-gray-500">
                  {template.pages?.length || 0} sayfa şablon
                </p>

                <div className="mt-4 pt-4 border-t border-scenario-light/20">
                  <p className="text-xs text-gray-500">
                    {template.genre === 'Drama' && 'Duygusal ve derinlikli hikayeler için'}
                    {template.genre === 'Komedi' && 'Eğlenceli ve komik senaryolar için'}
                    {template.genre === 'Gerilim' && 'Heyecan verici ve gizemli hikayeler için'}
                  </p>
                </div>
              </button>
            );
          })}
        </div>

        {/* Footer */}
        <div className="text-center mt-12 text-gray-500 text-sm animate-fade-in-up" style={{ animationDelay: '0.5s' }}>
          <p>Şablon seçtikten sonra AI destekli senaryo yazımına başlayabilirsiniz</p>
        </div>
      </div>
    </div>
  );
};

export default TemplateSelector;
