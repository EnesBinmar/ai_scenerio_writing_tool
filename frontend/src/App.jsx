import React, { useState, useEffect, useCallback } from 'react';
import Header from './components/Header';
import LeftPanel from './components/LeftPanel';
import ScriptEditor from './components/ScriptEditor';
import TemplateSelector from './components/TemplateSelector';
import { scenarioApi } from './api';

// Default templates for offline/demo mode
const DEFAULT_TEMPLATES = [
  {
    id: "drama_template",
    title: "Drama Senaryo Şablonu",
    genre: "Drama",
    pages: [
      { page_number: 1, title: "AÇILIŞ SAHNESİ", content: "FADE IN:\n\nDIŞ. ŞEHİR MANZARASI - GÜNDÜZ\n\n[Şehrin genel görünümü]\n\nİÇ. ANA KARAKTERİN EVİ - SALON\n\nANA KARAKTER\n(düşünceli)\n[Açılış repliği]\n\n---\nNotlar:\n- Karakteri tanıtın\n- Ortamı belirleyin" },
      { page_number: 2, title: "ÇATIŞMANIN BAŞLANGICI", content: "İÇ. MEKAN - ZAMAN\n\n[Sahne açıklaması]\n\nANA KARAKTER\n[Diyalog]\n\nYARDIMCI KARAKTER\n[Diyalog]\n\n---\nNotlar:\n- Ana çatışmayı ortaya koyun" },
      { page_number: 3, title: "GELİŞME", content: "DIŞ/İÇ. MEKAN - ZAMAN\n\n[Sahne değişimi]\n\nANA KARAKTER (V.O.)\n[İç ses]\n\n---\nNotlar:\n- Hikayeyi ilerletin" },
      { page_number: 4, title: "DORUK NOKTASI", content: "İÇ. KRİTİK MEKAN - ZAMAN\n\n[Gerilimin en yüksek anı]\n\nANA KARAKTER\n(yoğun)\n[Önemli replik]\n\n---\nNotlar:\n- Kritik karar anı" },
      { page_number: 5, title: "ÇÖZÜM VE KAPANIŞ", content: "DIŞ. FİNAL MEKANI - ZAMAN\n\n[Olayların çözümü]\n\nFADE OUT.\n\nSON\n\n---\nNotlar:\n- Tatmin edici son" },
    ]
  },
  {
    id: "comedy_template",
    title: "Komedi Senaryo Şablonu",
    genre: "Komedi",
    pages: [
      { page_number: 1, title: "KOMİK AÇILIŞ", content: "FADE IN:\n\nİÇ. KOMİK MEKAN - GÜNDÜZ\n\n[Komik durumla açılış]\n\nANA KARAKTER\n(şaşkın)\n[Komik replik]\n\n---\nNotlar:\n- Hemen gülümseten açılış" },
      { page_number: 2, title: "KOMİK DURUM", content: "İÇ/DIŞ. MEKAN - ZAMAN\n\n[Durumun karmaşıklaşması]\n\n[Yanlış anlama]\n\n---\nNotlar:\n- Tempo hızlı olsun" },
      { page_number: 3, title: "KAOS", content: "İÇ. MEKAN - ZAMAN\n\n[Her şey ters gidiyor]\n\n[Zincirleme komik olaylar]\n\n---\nNotlar:\n- Fiziksel komedi" },
      { page_number: 4, title: "EN KOMİK AN", content: "İÇ. MEKAN - ZAMAN\n\n[Komiğin doruk noktası]\n\n[Büyük komik patlama]\n\n---\nNotlar:\n- En büyük gülme anı" },
      { page_number: 5, title: "MUTLU SON", content: "DIŞ. MEKAN - GÜNDÜZ\n\n[Her şey düzeliyor]\n\n[Final espirisi]\n\nFADE OUT.\n\nSON\n\n---\nNotlar:\n- Güldürerek uğurlayın" },
    ]
  },
  {
    id: "thriller_template",
    title: "Gerilim Senaryo Şablonu",
    genre: "Gerilim",
    pages: [
      { page_number: 1, title: "GERİLİMLİ AÇILIŞ", content: "FADE IN:\n\nDIŞ. KARANLIK MEKAN - GECE\n\n[Tedirgin edici atmosfer]\n\nANA KARAKTER\n(tedirgin)\n[Merak uyandırıcı replik]\n\n---\nNotlar:\n- Hemen gerilim oluşturun" },
      { page_number: 2, title: "İPUÇLARI", content: "İÇ. MEKAN - ZAMAN\n\n[İlk ipuçları]\n\n[Gizemli keşif]\n\n---\nNotlar:\n- Yanlış yönlendirmeler" },
      { page_number: 3, title: "TEHLİKE", content: "İÇ/DIŞ. MEKAN - GECE\n\n[Tehlike belirginleşiyor]\n\n[Takip sahnesi]\n\n---\nNotlar:\n- Zaman baskısı oluşturun" },
      { page_number: 4, title: "BÜYÜK İFŞA", content: "İÇ. KRİTİK MEKAN - GECE\n\n[Gerçek ortaya çıkıyor]\n\nANTAGONİST\n[İfşa]\n\n---\nNotlar:\n- Büyük twist" },
      { page_number: 5, title: "YÜZLEŞME VE SON", content: "DIŞ/İÇ. FİNAL MEKANI - GECE/ŞAFAK\n\n[Son yüzleşme]\n\n[Gerilimli final]\n\nFADE OUT.\n\nSON\n\n---\nNotlar:\n- Beklenmedik çözüm" },
    ]
  }
];

function App() {
  const [templates, setTemplates] = useState(DEFAULT_TEMPLATES);
  const [selectedTemplate, setSelectedTemplate] = useState(null);
  const [scenario, setScenario] = useState(null);
  const [currentPage, setCurrentPage] = useState(1);
  const [scriptContent, setScriptContent] = useState('');
  const [scripts, setScripts] = useState({});
  
  // AI Analysis States
  const [pageSummary, setPageSummary] = useState('');
  const [overallSummary, setOverallSummary] = useState('');
  const [suggestion, setSuggestion] = useState('');
  
  // Loading States
  const [isLoading, setIsLoading] = useState(false);
  const [isSaving, setIsSaving] = useState(false);
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  // Fetch templates on mount
  useEffect(() => {
    const fetchTemplates = async () => {
      try {
        const response = await scenarioApi.getTemplates();
        if (response.data && response.data.length > 0) {
          setTemplates(response.data);
        }
      } catch (error) {
        console.log('Backend not available, using default templates');
      }
    };
    fetchTemplates();
  }, []);

  // Handle template selection
  const handleTemplateSelect = async (template) => {
    setSelectedTemplate(template);
    setIsLoading(true);
    
    try {
      const response = await scenarioApi.createScenario({
        title: template.title,
        genre: template.genre,
        template_id: template.id
      });
      
      setScenario(response.data.scenario);
      setCurrentPage(1);
      setScripts({});
      setScriptContent('');
    } catch (error) {
      console.log('Backend not available, using local mode');
      // Create local scenario
      setScenario({
        id: 'local-' + Date.now(),
        title: template.title,
        genre: template.genre,
        pages: template.pages,
        scripts: {}
      });
      setCurrentPage(1);
      setScripts({});
      setScriptContent('');
    }
    
    setIsLoading(false);
  };

  // Handle page change
  const handlePageChange = (pageNumber) => {
    if (pageNumber < 1 || pageNumber > (scenario?.pages?.length || 0)) return;
    
    // Save current content before switching
    if (scriptContent) {
      setScripts(prev => ({
        ...prev,
        [currentPage]: scriptContent
      }));
    }
    
    setCurrentPage(pageNumber);
    setScriptContent(scripts[pageNumber] || '');
  };

  // Handle content change
  const handleContentChange = (content) => {
    setScriptContent(content);
  };

  // Handle save
  const handleSave = async () => {
    setIsSaving(true);
    
    try {
      if (scenario?.id && !scenario.id.startsWith('local-')) {
        await scenarioApi.updateScript(scenario.id, currentPage, scriptContent);
      }
      
      setScripts(prev => ({
        ...prev,
        [currentPage]: scriptContent
      }));
    } catch (error) {
      console.log('Save to backend failed, saved locally');
      setScripts(prev => ({
        ...prev,
        [currentPage]: scriptContent
      }));
    }
    
    setIsSaving(false);
  };

  // Handle AI analysis
  const handleAnalyze = async () => {
    setIsAnalyzing(true);
    
    try {
      const allScripts = Object.entries(scripts)
        .sort(([a], [b]) => parseInt(a) - parseInt(b))
        .map(([_, content]) => content);
      
      if (scriptContent && !allScripts.includes(scriptContent)) {
        allScripts.push(scriptContent);
      }

      const response = await scenarioApi.analyze({
        scenario_id: scenario.id,
        current_page: currentPage,
        user_input: scriptContent,
        previous_scripts: allScripts
      });
      
      setPageSummary(response.data.page_summary);
      setOverallSummary(response.data.overall_summary);
      setSuggestion(response.data.suggestion);
    } catch (error) {
      console.log('AI analysis not available, using mock responses');
      // Mock responses for demo
      setPageSummary(`Sayfa ${currentPage}: Bu sayfada ${scriptContent.split(' ').length} kelimelik bir içerik bulunmaktadır.`);
      setOverallSummary(`Şu ana kadar ${Object.keys(scripts).length + (scriptContent ? 1 : 0)} sayfa üzerinde çalışıyorsunuz.`);
      setSuggestion('Karakterlerinizin motivasyonlarını güçlendirmek için geçmişe dair ipuçları ekleyebilirsiniz. Diyalogları daha doğal hale getirmek için karakterlerin konuşma tarzlarını farklılaştırın.');
    }
    
    setIsAnalyzing(false);
  };

  // Handle home navigation
  const handleHome = () => {
    setSelectedTemplate(null);
    setScenario(null);
    setCurrentPage(1);
    setScriptContent('');
    setScripts({});
    setPageSummary('');
    setOverallSummary('');
    setSuggestion('');
  };

  // Get current page template content
  const getCurrentTemplateContent = () => {
    const page = scenario?.pages?.find(p => p.page_number === currentPage);
    return page?.content || '';
  };

  // Render template selector if no scenario is active
  if (!scenario) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-scenario-dark via-scenario-medium to-scenario-light">
        <Header onHome={handleHome} />
        <TemplateSelector 
          templates={templates}
          selectedId={selectedTemplate?.id}
          onSelect={handleTemplateSelect}
        />
      </div>
    );
  }

  // Main editor view
  return (
    <div className="min-h-screen h-screen flex flex-col bg-gradient-to-br from-scenario-dark via-scenario-medium to-scenario-light">
      <Header 
        scenarioTitle={scenario.title}
        onHome={handleHome}
      />
      
      <div className="flex-1 flex overflow-hidden">
        <LeftPanel 
          pageSummary={pageSummary}
          overallSummary={overallSummary}
          suggestion={suggestion}
          isLoading={isAnalyzing}
        />
        
        <ScriptEditor
          currentPage={currentPage}
          pages={scenario.pages}
          scriptContent={scriptContent}
          templateContent={getCurrentTemplateContent()}
          onContentChange={handleContentChange}
          onPageChange={handlePageChange}
          onSave={handleSave}
          onAnalyze={handleAnalyze}
          isSaving={isSaving}
          isAnalyzing={isAnalyzing}
        />
      </div>
    </div>
  );
}

export default App;
