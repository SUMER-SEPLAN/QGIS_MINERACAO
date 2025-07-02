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
        "data/UnidadesdeConservaoEstadualPI_5.js",
        "data/UnidadesdeConservaoFederalPIICMBIO2023_6.js",
        "data/ZonadeAmortecimentodasUCsPI3Km_7.js",
        "data/LinhaImperial_8.js",
        "data/reaLitgio_9.js",
        "data/Litologia_10.js",
        "data/TerritriodeDesenvolvimento_11.js",
        "data/Municpios_12.js",
        "data/Litologiadetalhada_13.js",
        "data/Rios_14.js",
        "data/Brio_15.js",
        "data/Amianto_16.js",
        "data/Argila_17.js",
        "data/Berlio_18.js",
        "data/Ametista_19.js",
        "data/Ouro_20.js",
        "data/Brita_21.js",
        "data/Calcednia_22.js",
        "data/Calcrio_23.js",
        "data/Caulim_24.js",
        "data/Cobre_25.js",
        "data/Diamante_26.js",
        "data/Dolomito_27.js",
        "data/Epsomita_28.js",
        "data/Ferro_29.js",
        "data/Gipsita_30.js",
        "data/Grafita_31.js",
        "data/Granito_32.js",
        "data/Halotriquita_33.js",
        "data/Mangans_34.js",
        "data/Mrmore_35.js",
        "data/Nquel_36.js",
        "data/Opala_37.js",
        "data/Fsforo_38.js",
        "data/Chumbo_39.js",
        "data/Pirita_40.js",
        "data/Quartzo_41.js",
        "data/Salitre_42.js",
        "data/Talco_43.js",
        "data/Titnio_44.js",
        "data/Urnio_45.js",
        "data/Vermiculita_46.js",
        "data/Rodovias_47.js",
        "data/Portos_48.js",
        "data/Aeroportos_49.js",
        "data/Ferrovias_50.js",
        "data/FASEAUTORIZAODEPESQUISA_51.js",
        "data/FASEAPTOPDISPONIBILIDADE_52.js",
        "data/FASECONCESSODELAVRA_53.js",
        "data/FASEDIREITODEREQUERERALAVRA_54.js",
        "data/FASEDISPONIBILIDADE_55.js",
        "data/FASELAVRAGARIMPEIRA_56.js",
        "data/FASELICENCIAMENTO_57.js",
        "data/FASEREGISTRODEEXTRAO_58.js",
        "data/FASEREQUERIMENTODELAVRA_59.js",
        "data/FASERECONHECIMENTOGEOLGICO_60.js",
        "data/FASEREQUERIMENTODELAVRA_61.js",
        "data/FASEREQUERIMENTODELICENCIAMENTO_62.js",
        "data/FASEREQUERIMENTODEPESQUISA_63.js",
        "data/FASEREQUERIMENTODEREGISTRODEEXTRAO_64.js",
        "data/DADONOCADASTRADO_65.js",
        "data/GIPSITA_66.js",
        "data/TERRASRARAS_67.js",
        "data/FOSFATO_68.js",
        "data/DIABSIO_69.js",
        "data/DIABSIOPBRITA_70.js",
        "data/CARVOMINERAL_71.js",
        "data/CALCEDNIA_72.js",
        "data/AMETISTA_73.js",
        "data/GEMA_74.js",
        "data/OPALA_75.js",
        "data/COBRE_76.js",
        "data/MINRIODECOBRE_77.js",
        "data/ANFIBOLITO_78.js",
        "data/MRMORE_79.js",
        "data/XISTO_80.js",
        "data/RUTILO_81.js",
        "data/MINRIODEURNIO_82.js",
        "data/CROMITA_83.js",
        "data/COLUMBITA_84.js",
        "data/MINRIODEALUMNIO_85.js",
        "data/MINRIODECROMO_86.js",
        "data/MINRIODEFERRO_87.js",
        "data/MINRIODELTIO_88.js",
        "data/MINRIODETITNIO_89.js",
        "data/GALENA_90.js",
        "data/CASSITERITA_91.js",
        "data/GRAFITA_92.js",
        "data/ILMENITA_93.js",
        "data/ARGILA_94.js",
        "data/ARGILAPCERVERMELHO_95.js",
        "data/ARGILAREFRATRIA_96.js",
        "data/ARGILITO_97.js",
        "data/ATAPULGITA_98.js",
        "data/SILTITO_99.js",
        "data/VERMICULITA_100.js",
        "data/TALCO_101.js",
        "data/LATERITA_102.js",
        "data/ARDSIA_103.js",
        "data/AREIA_104.js",
        "data/CASCALHO_105.js",
        "data/CONGLOMERADO_106.js",
        "data/ARENITO_107.js",
        "data/SAIBRO_108.js",
        "data/SUBS_SEIXOS_109.js",
        "data/CAULIM_110.js",
        "data/NQUEL_111.js",
        "data/MINRIODENQUEL_112.js",
        "data/CONCHASCALCRIAS_113.js",
        "data/CALCRIO_114.js",
        "data/CALCRIOCALCTICO_115.js",
        "data/CALCRIODOLOMTICO_116.js",
        "data/DIAMANTE_117.js",
        "data/DIAMANTEINDUSTRIAL_118.js",
        "data/MINRIODEMAGNSIO_119.js",
        "data/MAGNESITA_120.js",
        "data/MINRIODEMANGANS_121.js",
        "data/MANGANS_122.js",
        "data/OURO_123.js",
        "data/MINRIODEOURO_124.js",
        "data/SUBS_QUARTZO_125.js",
        "data/SUBS_QUARTZITO_126.js",
        "data/SAISDEMAGNSIO_127.js",
        "data/SAISDEPOTSSIO_128.js",
        "data/BASALTO_129.js",
        "data/DIORITO_130.js",
        "data/GNAISSE_131.js",
        "data/SIENITO_132.js",
        "data/GRANITO_133.js",
        "data/GRANITOPBRITA_134.js",
        "data/GRANULITO_135.js",
        "data/GUAMINERAL_136.js",
        "data/GUAMINERALALCBIC_137.js",
        "data/GUAMINERALCARBOGS_138.js",
        "data/GUAMINERALPOTVELDEMESA_139.js"
    ]

    # Camadas que devem carregar imediatamente (com os dados no HTML)
    # Extraídos dos seus 'camadas que vão carregar' da pasta 'data/'
    initially_loaded_scripts = [
        "data/Standard_2.js",
        "data/LinhaImperial_8.js",
        "data/reaLitgio_9.js",
        "data/Litologia_10.js"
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