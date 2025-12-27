import React from 'react';
import { FileText, ChevronLeft, ChevronRight, Save, Wand2 } from 'lucide-react';

const ScriptEditor = ({ 
  currentPage, 
  pages, 
  scriptContent, 
  templateContent,
  onContentChange, 
  onPageChange,
  onSave,
  onAnalyze,
  isSaving,
  isAnalyzing
}) => {
  const totalPages = pages?.length || 0;
  const page = pages?.find(p => p.page_number === currentPage);

  return (
    <div className="flex-1 flex flex-col bg-scenario-dark/30 backdrop-blur-sm">
      {/* Top Toolbar */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-scenario-light/30 bg-scenario-medium/30">
        {/* Page Navigation */}
        <div className="flex items-center gap-4">
          <button
            onClick={() => onPageChange(currentPage - 1)}
            disabled={currentPage <= 1}
            className="p-2 rounded-lg bg-scenario-light/30 hover:bg-scenario-light/50 disabled:opacity-30 disabled:cursor-not-allowed transition-all"
          >
            <ChevronLeft className="w-5 h-5" />
          </button>
          
          <div className="flex items-center gap-2">
            <FileText className="w-5 h-5 text-scenario-gold" />
            <span className="font-medium">
              Sayfa {currentPage} / {totalPages}
            </span>
          </div>

          <button
            onClick={() => onPageChange(currentPage + 1)}
            disabled={currentPage >= totalPages}
            className="p-2 rounded-lg bg-scenario-light/30 hover:bg-scenario-light/50 disabled:opacity-30 disabled:cursor-not-allowed transition-all"
          >
            <ChevronRight className="w-5 h-5" />
          </button>
        </div>

        {/* Page Title */}
        <h2 className="text-xl font-bold text-scenario-gold">
          {page?.title || `Sayfa ${currentPage}`}
        </h2>

        {/* Action Buttons */}
        <div className="flex items-center gap-3">
          <button
            onClick={onAnalyze}
            disabled={isAnalyzing}
            className="flex items-center gap-2 px-4 py-2 rounded-lg bg-scenario-accent/80 hover:bg-scenario-accent transition-all disabled:opacity-50"
          >
            {isAnalyzing ? (
              <div className="animate-spin rounded-full h-4 w-4 border-2 border-white border-t-transparent"></div>
            ) : (
              <Wand2 className="w-4 h-4" />
            )}
            <span>Analiz Et</span>
          </button>

          <button
            onClick={onSave}
            disabled={isSaving}
            className="flex items-center gap-2 px-4 py-2 rounded-lg bg-scenario-gold/80 hover:bg-scenario-gold text-scenario-dark font-medium transition-all disabled:opacity-50"
          >
            {isSaving ? (
              <div className="animate-spin rounded-full h-4 w-4 border-2 border-scenario-dark border-t-transparent"></div>
            ) : (
              <Save className="w-4 h-4" />
            )}
            <span>Kaydet</span>
          </button>
        </div>
      </div>

      {/* Editor Area */}
      <div className="flex-1 flex gap-4 p-6 overflow-hidden">
        {/* Template Reference */}
        <div className="w-1/3 flex flex-col">
          <div className="flex items-center gap-2 mb-3">
            <span className="text-sm font-medium text-gray-400">📋 Şablon Referansı</span>
          </div>
          <div className="flex-1 bg-scenario-dark/60 rounded-xl border border-scenario-light/20 p-4 overflow-y-auto">
            <pre className="font-screenplay text-sm text-gray-400 whitespace-pre-wrap leading-relaxed">
              {templateContent || "Şablon içeriği yükleniyor..."}
            </pre>
          </div>
        </div>

        {/* Main Script Editor */}
        <div className="flex-1 flex flex-col">
          <div className="flex items-center gap-2 mb-3">
            <span className="text-sm font-medium text-scenario-gold">✍️ Senaryonuz</span>
          </div>
          <textarea
            value={scriptContent}
            onChange={(e) => onContentChange(e.target.value)}
            placeholder="Senaryonuzu buraya yazın...

Karakterlerinizi tanıtın, sahneyi kurgulayın.
AI asistan size yardımcı olacak!"
            className="flex-1 script-editor font-screenplay text-base p-6 rounded-xl resize-none text-gray-200 placeholder-gray-500 leading-relaxed"
          />
        </div>
      </div>

      {/* Page Dots Navigation */}
      <div className="flex justify-center gap-2 pb-4">
        {pages?.map((p) => (
          <button
            key={p.page_number}
            onClick={() => onPageChange(p.page_number)}
            className={`w-3 h-3 rounded-full transition-all ${
              p.page_number === currentPage
                ? 'bg-scenario-accent scale-125'
                : 'bg-scenario-light/50 hover:bg-scenario-light'
            }`}
            title={p.title}
          />
        ))}
      </div>
    </div>
  );
};

export default ScriptEditor;
