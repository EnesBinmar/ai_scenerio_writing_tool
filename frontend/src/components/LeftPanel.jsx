import React from 'react';
import { BookOpen, Sparkles, History, Lightbulb } from 'lucide-react';

const SummaryCard = ({ title, icon: Icon, content, color, isLoading }) => {
  return (
    <div className={`info-card rounded-xl p-4 bg-gradient-to-br ${color} backdrop-blur-sm animate-fade-in-up`}>
      <div className="flex items-center gap-2 mb-3">
        <Icon className="w-5 h-5 text-scenario-gold" />
        <h3 className="font-semibold text-scenario-gold text-sm uppercase tracking-wide">
          {title}
        </h3>
      </div>
      <div className="text-gray-300 text-sm leading-relaxed">
        {isLoading ? (
          <div className="flex items-center gap-2">
            <div className="animate-spin rounded-full h-4 w-4 border-2 border-scenario-gold border-t-transparent"></div>
            <span className="text-gray-400">Analiz ediliyor...</span>
          </div>
        ) : (
          <p>{content || "Henüz içerik yok. Yazmaya başladığınızda burası güncellenecek."}</p>
        )}
      </div>
    </div>
  );
};

const LeftPanel = ({ pageSummary, overallSummary, suggestion, isLoading }) => {
  return (
    <div className="w-80 flex-shrink-0 bg-scenario-dark/50 backdrop-blur-md border-r border-scenario-light/30 p-4 flex flex-col gap-4 overflow-y-auto">
      {/* Header */}
      <div className="flex items-center gap-2 pb-3 border-b border-scenario-light/30">
        <Sparkles className="w-6 h-6 text-scenario-accent" />
        <h2 className="text-lg font-bold text-white">AI Asistan</h2>
      </div>

      {/* Overall Summary Card */}
      <SummaryCard
        title="Genel Özet"
        icon={BookOpen}
        content={overallSummary}
        color="from-scenario-medium/80 to-scenario-dark/80"
        isLoading={isLoading}
      />

      {/* Previous Script Summary Card */}
      <SummaryCard
        title="Sayfa Özeti"
        icon={History}
        content={pageSummary}
        color="from-scenario-light/60 to-scenario-medium/60"
        isLoading={isLoading}
      />

      {/* AI Suggestion Card */}
      <div className="info-card rounded-xl p-4 bg-gradient-to-br from-scenario-accent/20 to-scenario-dark/80 backdrop-blur-sm animate-fade-in-up flex-grow">
        <div className="flex items-center gap-2 mb-3">
          <Lightbulb className="w-5 h-5 text-scenario-gold" />
          <h3 className="font-semibold text-scenario-gold text-sm uppercase tracking-wide">
            Yazım Önerisi
          </h3>
        </div>
        <div className="text-gray-300 text-sm leading-relaxed">
          {isLoading ? (
            <div className="flex items-center gap-2">
              <div className="animate-spin rounded-full h-4 w-4 border-2 border-scenario-gold border-t-transparent"></div>
              <span className="text-gray-400">Öneri hazırlanıyor...</span>
            </div>
          ) : (
            <p className="italic">{suggestion || "Yazmaya başlayın, size öneriler sunalım."}</p>
          )}
        </div>
      </div>

      {/* Tips Section */}
      <div className="mt-auto pt-4 border-t border-scenario-light/30">
        <p className="text-xs text-gray-500">
          💡 İpucu: Yazdıkça AI asistan size anlık öneriler sunacak ve hikayenizi analiz edecek.
        </p>
      </div>
    </div>
  );
};

export default LeftPanel;
