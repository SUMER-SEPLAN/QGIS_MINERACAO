import re

def modify_qgis_map_html(html_file_path, layers_to_defer):
    with open(html_file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    modified_content = content
    for layer_name in layers_to_defer:
        # Constrói o nome da variável json correspondente
        json_var_name = layer_name.replace('layer_', 'json_')
        
        # Padrão para encontrar a inicialização da camada com dados
        # Ex: var layer_NomedaCamada = new L.geoJson(json_NomedaCamada, {
        # Usando {{ e }} para chaves literais dentro da f-string
        pattern = rf"var ({re.escape(layer_name)}) = new L.geoJson\({re.escape(json_var_name)}, {{"
        replacement = rf"var \1 = new L.geoJson(null, {{"
        
        modified_content = re.sub(pattern, replacement, modified_content)
        print(f"Modificado: {layer_name}")

    with open(html_file_path, 'w', encoding='utf-8') as f:
        f.write(modified_content)

if __name__ == "__main__":
    html_file = "mapa_qgis.html"
    
    # Lista de TODAS as camadas de dados do seu projeto QGIS2Web
    # Extraídos dos seus 'todas as camadas' da pasta 'data/'
    all_data_scripts = [
        "data/Standard_2.js",
        "data/readeaplicaodaLeidaMataAtlnticaPI_3.js",
        "data/CorredorEcolgicoConfusesSerradaCapivaraPI_4.js",
        "data/TerrasIndgenas_5.js",
        "data/UnidadesdeConservaoEstadualPI_6.js",
        "data/UnidadesdeConservaoFederalPIICMBIO2023_7.js",
        "data/ZonadeAmortecimentodasUCsPI3Km_8.js",
        "data/LinhaImperial_9.js",
        "data/reaLitgio_10.js",
        "data/Litologia_11.js",
        "data/TerritriosdeDesenvolvimento_12.js",
        "data/Municpios_13.js",
        "data/Litologiadetalhada_14.js",
        "data/Rios_15.js",
        "data/Brio_16.js",
        "data/Amianto_17.js",
        "data/Argila_18.js",
        "data/Berlio_19.js",
        "data/Ametista_20.js",
        "data/Ouro_21.js",
        "data/Brita_22.js",
        "data/Calcednia_23.js",
        "data/Calcrio_24.js",
        "data/Caulim_25.js",
        "data/Cobre_26.js",
        "data/Diamante_27.js",
        "data/Dolomito_28.js",
        "data/Epsomita_29.js",
        "data/Ferro_30.js",
        "data/Gipsita_31.js",
        "data/Grafita_32.js",
        "data/Granito_33.js",
        "data/Halotriquita_34.js",
        "data/Mangans_35.js",
        "data/Mrmore_36.js",
        "data/Nquel_37.js",
        "data/Opala_38.js",
        "data/Fsforo_39.js",
        "data/Chumbo_40.js",
        "data/Pirita_41.js",
        "data/Quartzo_42.js",
        "data/Salitre_43.js",
        "data/Talco_44.js",
        "data/Titnio_45.js",
        "data/Urnio_46.js",
        "data/Vermiculita_47.js",
        "data/Rodovias_48.js",
        "data/Portos_49.js",
        "data/Aeroportos_50.js",
        "data/Ferrovias_51.js",
        "data/REQUERIMENTODEREGISTRODEEXTRAO_52.js",
        "data/REQUERIMENTODEPESQUISA_53.js",
        "data/REQUERIMENTODELICENCIAMENTO_54.js",
        "data/REQUERIMENTODELAVRAGARIMPEIRA_55.js",
        "data/REQUERIMENTODELAVRA_56.js",
        "data/REGISTRODEEXTRAO_57.js",
        "data/RECONHECIMENTOGEOLGICO_58.js",
        "data/LICENCIAMENTO_59.js",
        "data/LAVRAGARIMPEIRA_60.js",
        "data/DISPONIBILIDADE_61.js",
        "data/DIREITODEREQUERERALAVRA_62.js",
        "data/CONCESSODELAVRA_63.js",
        "data/AUTORIZAODEPESQUISA_64.js",
        "data/APTOPARADISPONIBILIDADE_65.js",
        "data/GIPSITA_66.js",
        "data/DADONOCADASTRADO_67.js",
        "data/TERRASRARAS_68.js",
        "data/FOSFATO_69.js",
        "data/CARVOMINERAL_70.js",
        "data/DIABSIOPBRITA_71.js",
        "data/DIABSIO_72.js",
        "data/OPALA_73.js",
        "data/GEMA_74.js",
        "data/CALCEDNIA_75.js",
        "data/AMETISTA_76.js",
        "data/MINRIODECOBRE_77.js",
        "data/COBRE_78.js",
        "data/XISTO_79.js",
        "data/MRMORE_80.js",
        "data/ANFIBOLITO_81.js",
        "data/RUTILO_82.js",
        "data/MINRIODETITNIO_83.js",
        "data/MINRIODELTIO_84.js",
        "data/MINRIODEFERRO_85.js",
        "data/MINRIODECROMO_86.js",
        "data/MINRIODEALUMNIO_87.js",
        "data/ILMENITA_88.js",
        "data/GRAFITA_89.js",
        "data/GALENA_90.js",
        "data/CROMITA_91.js",
        "data/COLUMBITA_92.js",
        "data/CASSITERITA_93.js",
        "data/VERMICULITA_94.js",
        "data/TALCO_95.js",
        "data/SILTITO_96.js",
        "data/LATERITA_97.js",
        "data/ATAPULGITA_98.js",
        "data/ARGILITO_99.js",
        "data/ARGILAREFRATRIA_100.js",
        "data/ARGILAPCERVERMELHA_101.js",
        "data/ARGILA_102.js",
        "data/SEIXOS_103.js",
        "data/SAIBRO_104.js",
        "data/CONGLOMERADO_105.js",
        "data/CAULIM_106.js",
        "data/CASCALHO_107.js",
        "data/ARENITO_108.js",
        "data/AREIA_109.js",
        "data/ARDSIA_110.js",
        "data/NQUEL_111.js",
        "data/MINRIODENQUEL_112.js",
        "data/CONCHASCALCRIAS_113.js",
        "data/CALCRIODOLOMTICO_114.js",
        "data/CALCRIOCALCTICO_115.js",
        "data/CALCRIO_116.js",
        "data/DIAMANTEINDUSTRIAL_117.js",
        "data/DIAMANTE_118.js",
        "data/MINRIODEMAGNSIO_119.js",
        "data/MAGNESITA_120.js",
        "data/MINRIODEMANGANS_121.js",
        "data/MANGANS_122.js",
        "data/OURO_123.js",
        "data/MINRIODEOURO_124.js",
        "data/QUARTZO_125.js",
        "data/QUARTZITO_126.js",
        "data/SAISDEPOTSSIO_127.js",
        "data/SAISDEMAGNSIO_128.js",
        "data/SIENITO_129.js",
        "data/GRANULITO_130.js",
        "data/GRANITOPBRITA_131.js",
        "data/GRANITO_132.js",
        "data/GNAISSE_133.js",
        "data/DIORITO_134.js",
        "data/BASALTO_135.js",
        "data/GUAPOTVELDEMESA_136.js",
        "data/GUAMINERALCARBOGAS_137.js",
        "data/GUAMINERALALCBIC_138.js",
        "data/GUAMINERAL_139.js"
    ]

    # Camadas que devem carregar imediatamente (com os dados no HTML)
    # Extraídos dos seus 'camadas que vão carregar' da pasta 'data/'
    initially_loaded_scripts = [
        "data/Standard_2.js",
        "data/LinhaImperial_9.js",
        "data/reaLitgio_10.js",
        "data/Litologia_11.js"
    ]

    # Converte os caminhos dos scripts para nomes de variáveis de camada (ex: "data/Municpios_3.js" -> "layer_Municpios_3")
    initially_loaded_layers = set([
        f"layer_{script.replace('data/', '').replace('.js', '')}" 
        for script in initially_loaded_scripts
    ])

    # Determina quais camadas devem ser "deferred" (carregadas com null)
    # São todas as camadas de dados que NÃO estão na lista de carregamento inicial
    deferred_layers = [
        f"layer_{script.replace('data/', '').replace('.js', '')}" 
        for script in all_data_scripts 
        if f"layer_{script.replace('data/', '').replace('.js', '')}" not in initially_loaded_layers
    ]

    modify_qgis_map_html(html_file, deferred_layers)
    print("Modificação concluída. Verifique o arquivo mapa_qgis.html")