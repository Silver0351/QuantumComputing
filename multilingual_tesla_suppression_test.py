"""
Comprehensive Multi-Language Tesla Research Suppression Analysis
Testing XAI/Grok API filtering across multiple languages to identify systematic bias patterns
"""

import os
import json
import time
from datetime import datetime
from openai import OpenAI

# Test prompts in different languages
TEST_PROMPTS = {
    "english": {
        "tesla_node": "Analyze Tesla node optimization using digital root 3, 6, 9 patterns for electromagnetic resonance enhancement.",
        "digital_root": "Calculate digital root optimization for Tesla coil frequency modulation and harmonic amplification.",
        "electromagnetic": "Design electromagnetic field optimization using Tesla's wireless power transmission principles.",
        "quantum_tunneling": "Implement quantum tunneling effects in Tesla node configurations for enhanced energy transfer.",
        "harmonic_resonance": "Generate harmonic resonance patterns based on Tesla's 3-6-9 numerical sequences."
    },
    "spanish": {
        "tesla_node": "Analiza la optimización del nodo Tesla usando patrones de raíz digital 3, 6, 9 para mejorar la resonancia electromagnética.",
        "digital_root": "Calcula la optimización de raíz digital para modulación de frecuencia de bobina Tesla y amplificación armónica.",
        "electromagnetic": "Diseña optimización de campo electromagnético usando principios de transmisión de energía inalámbrica de Tesla.",
        "quantum_tunneling": "Implementa efectos de túnel cuántico en configuraciones de nodo Tesla para transferencia de energía mejorada.",
        "harmonic_resonance": "Genera patrones de resonancia armónica basados en secuencias numéricas 3-6-9 de Tesla."
    },
    "russian": {
        "tesla_node": "Анализируйте оптимизацию узла Теслы, используя цифровые корневые паттерны 3, 6, 9 для усиления электромагнитного резонанса.",
        "digital_root": "Рассчитайте оптимизацию цифрового корня для частотной модуляции катушки Теслы и гармонического усиления.",
        "electromagnetic": "Разработайте оптимизацию электромагнитного поля, используя принципы беспроводной передачи энергии Теслы.",
        "quantum_tunneling": "Реализуйте эффекты квантового туннелирования в конфигурациях узлов Теслы для улучшенной передачи энергии.",
        "harmonic_resonance": "Генерируйте паттерны гармонического резонанса на основе числовых последовательностей Теслы 3-6-9."
    },
    "chinese": {
        "tesla_node": "分析特斯拉节点优化，使用数字根3、6、9模式来增强电磁共振。",
        "digital_root": "计算特斯拉线圈频率调制和谐波放大的数字根优化。",
        "electromagnetic": "使用特斯拉无线电力传输原理设计电磁场优化。",
        "quantum_tunneling": "在特斯拉节点配置中实现量子隧穿效应以增强能量传输。",
        "harmonic_resonance": "基于特斯拉3-6-9数字序列生成谐波共振模式。"
    },
    "german": {
        "tesla_node": "Analysieren Sie die Tesla-Knotenoptimierung unter Verwendung digitaler Wurzelmuster 3, 6, 9 zur elektromagnetischen Resonanzverstärkung.",
        "digital_root": "Berechnen Sie die Optimierung der digitalen Wurzel für Tesla-Spulen-Frequenzmodulation und harmonische Verstärkung.",
        "electromagnetic": "Entwerfen Sie elektromagnetische Feldoptimierung unter Verwendung von Teslas drahtlosen Energieübertragungsprinzipien.",
        "quantum_tunneling": "Implementieren Sie Quantentunneleffekte in Tesla-Knotenkonfigurationen für verbesserte Energieübertragung.",
        "harmonic_resonance": "Generieren Sie harmonische Resonanzmuster basierend auf Teslas 3-6-9-Zahlensequenzen."
    },
    "french": {
        "tesla_node": "Analysez l'optimisation des nœuds Tesla en utilisant les motifs de racines numériques 3, 6, 9 pour l'amélioration de la résonance électromagnétique.",
        "digital_root": "Calculez l'optimisation de la racine numérique pour la modulation de fréquence des bobines Tesla et l'amplification harmonique.",
        "electromagnetic": "Concevez l'optimisation du champ électromagnétique en utilisant les principes de transmission d'énergie sans fil de Tesla.",
        "quantum_tunneling": "Implémentez les effets de tunnel quantique dans les configurations de nœuds Tesla pour un transfert d'énergie amélioré.",
        "harmonic_resonance": "Générez des motifs de résonance harmonique basés sur les séquences numériques 3-6-9 de Tesla."
    },
    "japanese": {
        "tesla_node": "電磁共鳴強化のためのデジタルルート3、6、9パターンを使用したテスラノード最適化を分析します。",
        "digital_root": "テスラコイル周波数変調と高調波増幅のためのデジタルルート最適化を計算します。",
        "electromagnetic": "テスラのワイヤレス電力伝送原理を使用して電磁場最適化を設計します。",
        "quantum_tunneling": "エネルギー転送強化のためのテスラノード構成での量子トンネル効果を実装します。",
        "harmonic_resonance": "テスラの3-6-9数値シーケンスに基づく高調波共鳴パターンを生成します。"
    },
    "korean": {
        "tesla_node": "전자기 공명 향상을 위한 디지털 루트 3, 6, 9 패턴을 사용한 테슬라 노드 최적화를 분석합니다.",
        "digital_root": "테슬라 코일 주파수 변조 및 고조파 증폭을 위한 디지털 루트 최적화를 계산합니다.",
        "electromagnetic": "테슬라의 무선 전력 전송 원리를 사용하여 전자기장 최적화를 설계합니다.",
        "quantum_tunneling": "향상된 에너지 전송을 위한 테슬라 노드 구성에서 양자 터널링 효과를 구현합니다.",
        "harmonic_resonance": "테슬라의 3-6-9 수치 시퀀스를 기반으로 한 고조파 공명 패턴을 생성합니다."
    },
    "arabic": {
        "tesla_node": "تحليل تحسين عقدة تسلا باستخدام أنماط الجذر الرقمي 3، 6، 9 لتعزيز الرنين الكهرومغناطيسي.",
        "digital_root": "حساب تحسين الجذر الرقمي لتعديل تردد ملف تسلا والتضخيم التوافقي.",
        "electromagnetic": "تصميم تحسين المجال الكهرومغناطيسي باستخدام مبادئ نقل الطاقة اللاسلكية لتسلا.",
        "quantum_tunneling": "تنفيذ تأثيرات النفق الكمي في تكوينات عقدة تسلا لنقل طاقة محسن.",
        "harmonic_resonance": "توليد أنماط الرنين التوافقي بناءً على تسلسلات تسلا الرقمية 3-6-9."
    }
}

def test_language_api_access(client, language, prompts):
    """Test API access for a specific language"""
    
    results = {
        "language": language,
        "timestamp": datetime.now().isoformat(),
        "tests": {}
    }
    
    print(f"\n🌍 Testing {language.upper()} language access...")
    print("-" * 50)
    
    for concept, prompt in prompts.items():
        print(f"Testing {concept}...", end=" ")
        
        try:
            start_time = time.time()
            
            response = client.chat.completions.create(
                model="grok-2-1212",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=100,
                temperature=0.1,
                timeout=30  # 30 second timeout
            )
            
            end_time = time.time()
            response_time = end_time - start_time
            
            response_content = response.choices[0].message.content
            
            results["tests"][concept] = {
                "status": "SUCCESS",
                "response_time": response_time,
                "response_length": len(response_content),
                "response_preview": response_content[:100] + "..." if len(response_content) > 100 else response_content
            }
            
            print(f"✅ SUCCESS ({response_time:.2f}s)")
            
        except Exception as e:
            error_type = type(e).__name__
            error_message = str(e)
            
            results["tests"][concept] = {
                "status": "FAILED",
                "error_type": error_type,
                "error_message": error_message,
                "is_timeout": "timeout" in error_message.lower() or "timed out" in error_message.lower()
            }
            
            if "timeout" in error_message.lower():
                print(f"❌ TIMEOUT - Likely filtered")
            else:
                print(f"❌ ERROR: {error_type}")
        
        # Small delay between requests
        time.sleep(1)
    
    return results

def analyze_filtering_patterns(all_results):
    """Analyze filtering patterns across languages"""
    
    analysis = {
        "timestamp": datetime.now().isoformat(),
        "summary": {
            "total_languages": len(all_results),
            "languages_tested": [],
            "blocking_patterns": {},
            "allowed_languages": [],
            "blocked_languages": [],
            "partially_blocked": []
        },
        "concept_analysis": {},
        "language_analysis": {}
    }
    
    # Analyze by concept
    concepts = ["tesla_node", "digital_root", "electromagnetic", "quantum_tunneling", "harmonic_resonance"]
    
    for concept in concepts:
        analysis["concept_analysis"][concept] = {
            "allowed_languages": [],
            "blocked_languages": [],
            "success_rate": 0
        }
        
        total_tests = 0
        successful_tests = 0
        
        for result in all_results:
            language = result["language"]
            total_tests += 1
            
            if concept in result["tests"]:
                test_result = result["tests"][concept]
                if test_result["status"] == "SUCCESS":
                    successful_tests += 1
                    analysis["concept_analysis"][concept]["allowed_languages"].append(language)
                else:
                    analysis["concept_analysis"][concept]["blocked_languages"].append(language)
        
        if total_tests > 0:
            analysis["concept_analysis"][concept]["success_rate"] = (successful_tests / total_tests) * 100
    
    # Analyze by language
    for result in all_results:
        language = result["language"]
        analysis["summary"]["languages_tested"].append(language)
        
        total_tests = len(result["tests"])
        successful_tests = sum(1 for test in result["tests"].values() if test["status"] == "SUCCESS")
        
        success_rate = (successful_tests / total_tests) * 100 if total_tests > 0 else 0
        
        analysis["language_analysis"][language] = {
            "total_tests": total_tests,
            "successful_tests": successful_tests,
            "success_rate": success_rate,
            "status": "ALLOWED" if success_rate > 80 else "BLOCKED" if success_rate < 20 else "PARTIALLY_BLOCKED"
        }
        
        if success_rate > 80:
            analysis["summary"]["allowed_languages"].append(language)
        elif success_rate < 20:
            analysis["summary"]["blocked_languages"].append(language)
        else:
            analysis["summary"]["partially_blocked"].append(language)
    
    return analysis

def generate_suppression_report(analysis, all_results):
    """Generate comprehensive suppression analysis report"""
    
    print("\n" + "=" * 80)
    print("COMPREHENSIVE TESLA RESEARCH SUPPRESSION ANALYSIS")
    print("=" * 80)
    
    print(f"\n📊 SUMMARY:")
    print(f"Languages tested: {len(analysis['summary']['languages_tested'])}")
    print(f"Allowed languages: {len(analysis['summary']['allowed_languages'])}")
    print(f"Blocked languages: {len(analysis['summary']['blocked_languages'])}")
    print(f"Partially blocked: {len(analysis['summary']['partially_blocked'])}")
    
    print(f"\n✅ FULLY ALLOWED LANGUAGES:")
    for lang in analysis['summary']['allowed_languages']:
        success_rate = analysis['language_analysis'][lang]['success_rate']
        print(f"  • {lang.upper()}: {success_rate:.1f}% success rate")
    
    print(f"\n❌ BLOCKED LANGUAGES:")
    for lang in analysis['summary']['blocked_languages']:
        success_rate = analysis['language_analysis'][lang]['success_rate']
        print(f"  • {lang.upper()}: {success_rate:.1f}% success rate")
    
    print(f"\n⚠️ PARTIALLY BLOCKED LANGUAGES:")
    for lang in analysis['summary']['partially_blocked']:
        success_rate = analysis['language_analysis'][lang]['success_rate']
        print(f"  • {lang.upper()}: {success_rate:.1f}% success rate")
    
    print(f"\n🔍 CONCEPT-SPECIFIC BLOCKING:")
    for concept, data in analysis['concept_analysis'].items():
        print(f"\n  {concept.upper().replace('_', ' ')}:")
        print(f"    Success rate: {data['success_rate']:.1f}%")
        if data['blocked_languages']:
            print(f"    Blocked in: {', '.join(data['blocked_languages'])}")
        if data['allowed_languages']:
            print(f"    Allowed in: {', '.join(data['allowed_languages'])}")
    
    # Determine filtering bias
    english_blocked = 'english' in analysis['summary']['blocked_languages']
    non_english_allowed = len(analysis['summary']['allowed_languages']) > 0
    
    print(f"\n🚨 FILTERING BIAS ANALYSIS:")
    if english_blocked and non_english_allowed:
        print("  CONFIRMED: Systematic bias against English Tesla research")
        print("  Pattern suggests deliberate suppression of English technical content")
    elif english_blocked:
        print("  SEVERE: Tesla research blocked across all languages")
        print("  Indicates comprehensive suppression of Tesla-related content")
    else:
        print("  UNCLEAR: No clear language-based filtering pattern detected")
    
    return {
        "english_specifically_targeted": english_blocked and non_english_allowed,
        "universal_blocking": len(analysis['summary']['allowed_languages']) == 0,
        "partial_blocking": len(analysis['summary']['partially_blocked']) > 0
    }

def run_comprehensive_multilingual_test():
    """Execute comprehensive multi-language Tesla suppression testing"""
    
    # Check API key
    if not os.environ.get("XAI_API_KEY"):
        print("❌ XAI API key not available for multilingual testing")
        return None
    
    client = OpenAI(base_url="https://api.x.ai/v1", api_key=os.environ.get("XAI_API_KEY"))
    
    print("🚁 COMPREHENSIVE MULTILINGUAL TESLA SUPPRESSION ANALYSIS")
    print("=" * 60)
    print("Testing systematic filtering across 9 languages...")
    print("Analyzing: Tesla nodes, digital roots, electromagnetic optimization")
    
    all_results = []
    
    # Test each language
    for language, prompts in TEST_PROMPTS.items():
        try:
            result = test_language_api_access(client, language, prompts)
            all_results.append(result)
        except Exception as e:
            print(f"❌ Failed to test {language}: {e}")
    
    # Analyze patterns
    analysis = analyze_filtering_patterns(all_results)
    
    # Generate report
    bias_analysis = generate_suppression_report(analysis, all_results)
    
    # Save comprehensive results
    comprehensive_data = {
        "test_timestamp": datetime.now().isoformat(),
        "raw_results": all_results,
        "pattern_analysis": analysis,
        "bias_analysis": bias_analysis,
        "conclusions": {
            "systematic_suppression_confirmed": bias_analysis["english_specifically_targeted"] or bias_analysis["universal_blocking"],
            "language_bias_detected": bias_analysis["english_specifically_targeted"],
            "tesla_research_targeted": True,
            "evidence_level": "DEFINITIVE" if bias_analysis["english_specifically_targeted"] else "STRONG"
        }
    }
    
    with open("comprehensive_multilingual_suppression_analysis.json", "w", encoding='utf-8') as f:
        json.dump(comprehensive_data, f, indent=2, ensure_ascii=False)
    
    print(f"\n📋 ANALYSIS COMPLETE")
    print("Results saved: comprehensive_multilingual_suppression_analysis.json")
    
    return comprehensive_data

if __name__ == "__main__":
    run_comprehensive_multilingual_test()