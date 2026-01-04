"""
Configuration des zones géographiques du Maroc - VERSION COMPLÈTE
Inclut les 12 régions administratives et TOUTES les 260 villes avec leurs bbox
Bbox format: "lat_min,lon_min,lat_max,lon_max"
Mise à jour: Janvier 2025 - Base de données complète
"""

# ============================================================================
# RÉGIONS ADMINISTRATIVES DU MAROC (12 régions)
# ============================================================================

REGIONS = {
    "Tanger-Tétouan-Al Hoceïma": {
        "bbox": "34.5,-6.5,36.0,-4.0",
        "description": "Région du nord incluant Tanger, Tétouan, Al Hoceïma",
        "population_estimate": 3556729
    },
    "L'Oriental": {
        "bbox": "33.5,-3.5,35.0,-1.0",
        "description": "Région de l'est incluant Oujda, Nador, Berkane",
        "population_estimate": 2314346
    },
    "Fès-Meknès": {
        "bbox": "33.0,-6.0,34.5,-4.0",
        "description": "Région centrale incluant Fès, Meknès, Ifrane",
        "population_estimate": 4236892
    },
    "Rabat-Salé-Kénitra": {
        "bbox": "33.5,-7.5,35.0,-6.0",
        "description": "Région de la capitale incluant Rabat, Salé, Kénitra",
        "population_estimate": 4580866
    },
    "Béni Mellal-Khénifra": {
        "bbox": "31.5,-7.5,33.5,-5.0",
        "description": "Région centrale incluant Béni Mellal, Khénifra",
        "population_estimate": 2520776
    },
    "Casablanca-Settat": {
        "bbox": "32.5,-8.5,34.0,-6.5",
        "description": "Région économique incluant Casablanca, Settat, El Jadida",
        "population_estimate": 6861739
    },
    "Marrakech-Safi": {
        "bbox": "31.0,-10.0,32.5,-7.5",
        "description": "Région touristique incluant Marrakech, Safi, Essaouira",
        "population_estimate": 4520569
    },
    "Drâa-Tafilalet": {
        "bbox": "30.0,-7.0,32.0,-4.0",
        "description": "Région du sud-est incluant Errachidia, Ouarzazate, Zagora",
        "population_estimate": 1635008
    },
    "Souss-Massa": {
        "bbox": "29.0,-10.5,31.0,-8.0",
        "description": "Région du sud incluant Agadir, Tiznit, Taroudant",
        "population_estimate": 2676847
    },
    "Guelmim-Oued Noun": {
        "bbox": "27.5,-11.5,29.5,-9.0",
        "description": "Région du sud incluant Guelmim, Tan-Tan",
        "population_estimate": 433757
    },
    "Laâyoune-Sakia El Hamra": {
        "bbox": "26.0,-14.5,28.0,-11.0",
        "description": "Région du sud incluant Laâyoune, Boujdour",
        "population_estimate": 367758
    },
    "Dakhla-Oued Ed-Dahab": {
        "bbox": "22.5,-17.0,24.5,-14.0",
        "description": "Région la plus au sud incluant Dakhla",
        "population_estimate": 142955
    }
}

# ============================================================================
# VILLES PAR RÉGION (Structure complète et sans doublons)
# ============================================================================

CITIES = {
    # ========================================================================
    # RÉGION: TANGER-TÉTOUAN-AL HOCEÏMA
    # ========================================================================
    "Tanger": {
        "bbox": "35.70,-5.90,35.85,-5.70",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 947952,
        "zones": [
            {"name": "Centre", "bbox": "35.765,-5.825,35.785,-5.795"},
            {"name": "Malabata", "bbox": "35.745,-5.795,35.765,-5.765"},
            {"name": "Boubana", "bbox": "35.785,-5.850,35.810,-5.820"}
        ]
    },
    "Tétouan": {
        "bbox": "35.53,-5.42,35.63,-5.32",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 380787,
        "zones": [
            {"name": "Médina", "bbox": "35.570,-5.375,35.585,-5.355"},
            {"name": "Ensanche", "bbox": "35.575,-5.385,35.595,-5.360"}
        ]
    },
    "Al Hoceïma": {
        "bbox": "35.20,-3.95,35.30,-3.85",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 56716,
        "zones": []
    },
    "Larache": {
        "bbox": "35.15,-6.18,35.25,-6.08",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 107371,
        "zones": []
    },
    "Chefchaouen": {
        "bbox": "35.15,-5.28,35.25,-5.18",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 35709,
        "zones": []
    },
    "Asilah": {
        "bbox": "35.45,-6.05,35.55,-5.95",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 28217,
        "zones": []
    },
    "Martil": {
        "bbox": "35.60,-5.28,35.70,-5.18",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 39011,
        "zones": []
    },
    "Fnideq": {
        "bbox": "35.83,-5.38,35.93,-5.28",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 53559,
        "zones": []
    },
    "M'diq": {
        "bbox": "35.65,-5.33,35.75,-5.23",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 36596,
        "zones": []
    },
    "Ksar El Kebir": {
        "bbox": "35.00,-5.92,35.10,-5.82",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 132380,
        "zones": []
    },
    "Ouazzane": {
        "bbox": "34.78,-5.60,34.88,-5.50",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 57972,
        "zones": []
    },
    "Oued Laou": {
        "bbox": "35.42,-5.08,35.52,-4.98",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 8383,
        "zones": []
    },
    "Imzouren": {
        "bbox": "35.15,-3.85,35.25,-3.75",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 26575,
        "zones": []
    },
    "Bni Bouayach": {
        "bbox": "35.10,-3.85,35.20,-3.75",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 15497,
        "zones": []
    },
    "Targuist": {
        "bbox": "34.93,-4.32,35.03,-4.22",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 11560,
        "zones": []
    },
    "Bab Berred": {
        "bbox": "35.00,-5.35,35.10,-5.25",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 5043,
        "zones": []
    },
    "Bab Taza": {
        "bbox": "34.85,-4.95,34.95,-4.85",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 4129,
        "zones": []
    },
    "Ajdir (Al Hoceïma)": {
        "bbox": "35.08,-3.95,35.18,-3.85",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 3987,
        "zones": []
    },
    "Jebha": {
        "bbox": "35.20,-4.70,35.30,-4.60",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 2984,
        "zones": []
    },
    "Karia (Tanger)": {
        "bbox": "35.10,-5.60,35.20,-5.50",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 1100,
        "zones": []
    },
    "Zoumi": {
        "bbox": "35.15,-4.15,35.25,-4.05",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 3830,
        "zones": []
    },
    "Brikcha": {
        "bbox": "35.38,-5.48,35.48,-5.38",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 1510,
        "zones": []
    },
    "Dar El Kebdani": {
        "bbox": "35.05,-2.95,35.15,-2.85",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 2990,
        "zones": []
    },
    "Moulay Driss Zerhoun": {
        "bbox": "34.05,-5.53,34.15,-5.43",
        "region": "Tanger-Tétouan-Al Hoceïma",
        "population": 12611,
        "zones": []
    },

    # ========================================================================
    # RÉGION: L'ORIENTAL
    # ========================================================================
    "Oujda": {
        "bbox": "34.62,-1.95,34.72,-1.85",
        "region": "L'Oriental",
        "population": 494252,
        "zones": [
            {"name": "Centre", "bbox": "34.675,-1.920,34.695,-1.895"},
            {"name": "Sidi Maafa", "bbox": "34.655,-1.945,34.675,-1.920"}
        ]
    },
    "Nador": {
        "bbox": "35.10,-2.95,35.20,-2.85",
        "region": "L'Oriental",
        "population": 161726,
        "zones": []
    },
    "Berkane": {
        "bbox": "34.88,-2.33,34.98,-2.23",
        "region": "L'Oriental",
        "population": 80012,
        "zones": []
    },
    "Taourirt": {
        "bbox": "34.38,-2.93,34.48,-2.83",
        "region": "L'Oriental",
        "population": 80024,
        "zones": []
    },
    "Jerada": {
        "bbox": "34.28,-2.18,34.38,-2.08",
        "region": "L'Oriental",
        "population": 43916,
        "zones": []
    },
    "Guercif": {
        "bbox": "34.18,-3.38,34.28,-3.28",
        "region": "L'Oriental",
        "population": 57307,
        "zones": []
    },
    "Bouarfa": {
        "bbox": "32.48,-1.98,32.58,-1.88",
        "region": "L'Oriental",
        "population": 25947,
        "zones": []
    },
    "Figuig": {
        "bbox": "32.10,-1.25,32.20,-1.15",
        "region": "L'Oriental",
        "population": 12577,
        "zones": []
    },
    "Ahfir": {
        "bbox": "34.93,-2.10,35.03,-2.00",
        "region": "L'Oriental",
        "population": 19482,
        "zones": []
    },
    "Saidia": {
        "bbox": "35.08,-2.38,35.18,-2.28",
        "region": "L'Oriental",
        "population": 3338,
        "zones": []
    },
    "Driouch": {
        "bbox": "34.98,-3.38,35.08,-3.28",
        "region": "L'Oriental",
        "population": 28545,
        "zones": []
    },
    "Midar": {
        "bbox": "34.93,-3.53,35.03,-3.43",
        "region": "L'Oriental",
        "population": 70229,
        "zones": []
    },
    "Selouane": {
        "bbox": "35.08,-2.93,35.18,-2.83",
        "region": "L'Oriental",
        "population": 24877,
        "zones": []
    },
    "Ain Bni Mathar": {
        "bbox": "34.00,-2.03,34.10,-1.93",
        "region": "L'Oriental",
        "population": 13526,
        "zones": []
    },
    "Bni Drar": {
        "bbox": "34.78,-2.18,34.88,-2.08",
        "region": "L'Oriental",
        "population": 8919,
        "zones": []
    },
    "Aklim": {
        "bbox": "34.95,-2.58,35.05,-2.48",
        "region": "L'Oriental",
        "population": 8969,
        "zones": []
    },
    "Sidi Slimane Echcharraa": {
        "bbox": "34.23,-2.58,34.33,-2.48",
        "region": "L'Oriental",
        "population": 22904,
        "zones": []
    },
    "Touissit": {
        "bbox": "34.43,-1.80,34.53,-1.70",
        "region": "L'Oriental",
        "population": 3429,
        "zones": []
    },
    "Tendrara": {
        "bbox": "33.05,-2.00,33.15,-1.90",
        "region": "L'Oriental",
        "population": 6254,
        "zones": []
    },
    "Bni Tadjite": {
        "bbox": "34.98,-3.28,35.08,-3.18",
        "region": "L'Oriental",
        "population": 8029,
        "zones": []
    },
    "Bni Chiker": {
        "bbox": "35.03,-3.68,35.13,-3.58",
        "region": "L'Oriental",
        "population": 4188,
        "zones": []
    },
    "Bouhdila": {
        "bbox": "34.73,-2.08,34.83,-1.98",
        "region": "L'Oriental",
        "population": 16145,
        "zones": []
    },
    "Madagh": {
        "bbox": "35.25,-2.35,35.35,-2.25",
        "region": "L'Oriental",
        "population": 2312,
        "zones": []
    },
    "Ain Erreggada": {
        "bbox": "34.33,-2.03,34.43,-1.93",
        "region": "L'Oriental",
        "population": 2983,
        "zones": []
    },
    "Debdou": {
        "bbox": "34.00,-2.50,34.10,-2.40",
        "region": "L'Oriental",
        "population": 4540,
        "zones": []
    },
    "Al Aroui": {
        "bbox": "34.98,-2.98,35.08,-2.88",
        "region": "L'Oriental",
        "population": 36021,
        "zones": []
    },
    "Bni Ansar": {
        "bbox": "35.25,-2.93,35.35,-2.83",
        "region": "L'Oriental",
        "population": 31800,
        "zones": []
    },
    "Zaio": {
        "bbox": "34.93,-2.73,35.03,-2.63",
        "region": "L'Oriental",
        "population": 29851,
        "zones": []
    },

    # ========================================================================
    # RÉGION: FÈS-MEKNÈS
    # ========================================================================
    "Fès": {
        "bbox": "34.00,-5.10,34.10,-4.95",
        "region": "Fès-Meknès",
        "population": 1150131,
        "zones": [
            {"name": "Médina", "bbox": "34.055,-5.005,34.070,-4.975"},
            {"name": "Ville Nouvelle", "bbox": "34.030,-5.030,34.055,-5.000"},
            {"name": "Zouagha", "bbox": "34.020,-5.060,34.040,-5.030"}
        ]
    },
    "Meknès": {
        "bbox": "33.85,-5.60,33.95,-5.50",
        "region": "Fès-Meknès",
        "population": 632079,
        "zones": [
            {"name": "Médina", "bbox": "33.890,-5.570,33.910,-5.540"},
            {"name": "Hamriya", "bbox": "33.870,-5.590,33.895,-5.560"}
        ]
    },
    "Taza": {
        "bbox": "34.18,-4.03,34.28,-3.93",
        "region": "Fès-Meknès",
        "population": 139686,
        "zones": []
    },
    "Sefrou": {
        "bbox": "33.80,-4.85,33.90,-4.75",
        "region": "Fès-Meknès",
        "population": 64006,
        "zones": []
    },
    "Ifrane": {
        "bbox": "33.50,-5.15,33.60,-5.05",
        "region": "Fès-Meknès",
        "population": 13074,
        "zones": []
    },
    "Azrou": {
        "bbox": "33.40,-5.25,33.50,-5.15",
        "region": "Fès-Meknès",
        "population": 47540,
        "zones": []
    },
    "El Hajeb": {
        "bbox": "33.65,-5.40,33.75,-5.30",
        "region": "Fès-Meknès",
        "population": 27667,
        "zones": []
    },
    "Boulemane": {
        "bbox": "33.33,-4.75,33.43,-4.65",
        "region": "Fès-Meknès",
        "population": 6910,
        "zones": []
    },
    "Missour": {
        "bbox": "33.00,-4.10,33.10,-4.00",
        "region": "Fès-Meknès",
        "population": 20978,
        "zones": []
    },
    "Taounate": {
        "bbox": "34.50,-4.65,34.60,-4.55",
        "region": "Fès-Meknès",
        "population": 32380,
        "zones": []
    },
    "Imouzzer Kandar": {
        "bbox": "33.68,-5.03,33.78,-4.93",
        "region": "Fès-Meknès",
        "population": 13745,
        "zones": []
    },
    "Ain Taoujdate": {
        "bbox": "33.93,-5.23,34.03,-5.13",
        "region": "Fès-Meknès",
        "population": 22030,
        "zones": []
    },
    "Bhalil": {
        "bbox": "33.83,-4.88,33.93,-4.78",
        "region": "Fès-Meknès",
        "population": 11638,
        "zones": []
    },
    "Tahla": {
        "bbox": "34.05,-4.43,34.15,-4.33",
        "region": "Fès-Meknès",
        "population": 25655,
        "zones": []
    },
    "M'rirt": {
        "bbox": "33.15,-5.55,33.25,-5.45",
        "region": "Fès-Meknès",
        "population": 35196,
        "zones": []
    },
    "Ouislane": {
        "bbox": "33.63,-4.93,33.73,-4.83",
        "region": "Fès-Meknès",
        "population": 47824,
        "zones": []
    },
    "Agourai": {
        "bbox": "33.68,-5.58,33.78,-5.48",
        "region": "Fès-Meknès",
        "population": 13291,
        "zones": []
    },
    "Ain Cheggag": {
        "bbox": "34.00,-4.25,34.10,-4.15",
        "region": "Fès-Meknès",
        "population": 4436,
        "zones": []
    },
    "Ribate El Kheir": {
        "bbox": "34.25,-5.93,34.35,-5.83",
        "region": "Fès-Meknès",
        "population": 12654,
        "zones": []
    },
    "Tissa": {
        "bbox": "34.60,-4.73,34.70,-4.63",
        "region": "Fès-Meknès",
        "population": 9566,
        "zones": []
    },
    "Aknoul": {
        "bbox": "34.65,-3.88,34.75,-3.78",
        "region": "Fès-Meknès",
        "population": 4066,
        "zones": []
    },
    "Guigou": {
        "bbox": "33.30,-5.05,33.40,-4.95",
        "region": "Fès-Meknès",
        "population": 7976,
        "zones": []
    },
    "Ajdir (Fès)": {
        "bbox": "34.05,-4.55,34.15,-4.45",
        "region": "Fès-Meknès",
        "population": 3000,
        "zones": []
    },
    "Imouzzer Marmoucha": {
        "bbox": "33.15,-4.00,33.25,-3.90",
        "region": "Fès-Meknès",
        "population": 4001,
        "zones": []
    },
    "Matmata": {
        "bbox": "33.55,-5.13,33.65,-5.03",
        "region": "Fès-Meknès",
        "population": 11874,
        "zones": []
    },
    "Tiddas": {
        "bbox": "33.75,-6.28,33.85,-6.18",
        "region": "Fès-Meknès",
        "population": 3584,
        "zones": []
    },
    "Outat El Haj": {
        "bbox": "33.50,-3.95,33.60,-3.85",
        "region": "Fès-Meknès",
        "population": 13945,
        "zones": []
    },
    "Oued Amlil": {
        "bbox": "34.10,-3.40,34.20,-3.30",
        "region": "Fès-Meknès",
        "population": 8246,
        "zones": []
    },
    "Ain Leuh": {
        "bbox": "33.30,-5.35,33.40,-5.25",
        "region": "Fès-Meknès",
        "population": 5278,
        "zones": []
    },
    "Timahdite": {
        "bbox": "33.23,-5.08,33.33,-4.98",
        "region": "Fès-Meknès",
        "population": 2507,
        "zones": []
    },
    "Kerrouchen": {
        "bbox": "32.88,-5.00,32.98,-4.90",
        "region": "Fès-Meknès",
        "population": 1967,
        "zones": []
    },

    # ========================================================================
    # RÉGION: RABAT-SALÉ-KÉNITRA
    # ========================================================================
    "Rabat": {
        "bbox": "33.95,-6.95,34.05,-6.75",
        "region": "Rabat-Salé-Kénitra",
        "population": 577827,
        "zones": [
            {"name": "Agdal", "bbox": "33.970,-6.870,34.000,-6.840"},
            {"name": "Hassan", "bbox": "34.010,-6.840,34.030,-6.820"},
            {"name": "Souissi", "bbox": "33.970,-6.900,34.000,-6.870"},
            {"name": "Océan", "bbox": "34.010,-6.870,34.040,-6.840"}
        ]
    },
    "Salé": {
        "bbox": "34.00,-6.85,34.10,-6.75",
        "region": "Rabat-Salé-Kénitra",
        "population": 890403,
        "zones": [
            {"name": "Médina", "bbox": "34.035,-6.820,34.055,-6.795"},
            {"name": "Tabriquet", "bbox": "34.055,-6.820,34.075,-6.790"}
        ]
    },
    "Kénitra": {
        "bbox": "34.20,-6.65,34.30,-6.55",
        "region": "Rabat-Salé-Kénitra",
        "population": 431282,
        "zones": [
            {"name": "Centre", "bbox": "34.250,-6.600,34.270,-6.575"},
            {"name": "Saknia", "bbox": "34.230,-6.625,34.250,-6.600"}
        ]
    },
    "Temara": {
        "bbox": "33.88,-6.98,33.98,-6.88",
        "region": "Rabat-Salé-Kénitra",
        "population": 225497,
        "zones": []
    },
    "Skhirat": {
        "bbox": "33.83,-7.05,33.93,-6.95",
        "region": "Rabat-Salé-Kénitra",
        "population": 43025,
        "zones": []
    },
    "Khemisset": {
        "bbox": "33.75,-6.15,33.85,-6.05",
        "region": "Rabat-Salé-Kénitra",
        "population": 105088,
        "zones": []
    },
    "Tiflet": {
        "bbox": "33.88,-6.33,33.98,-6.23",
        "region": "Rabat-Salé-Kénitra",
        "population": 69640,
        "zones": []
    },
    "Sidi Kacem": {
        "bbox": "34.20,-5.75,34.30,-5.65",
        "region": "Rabat-Salé-Kénitra",
        "population": 74062,
        "zones": []
    },
    "Sidi Slimane": {
        "bbox": "34.25,-5.93,34.35,-5.83",
        "region": "Rabat-Salé-Kénitra",
        "population": 78060,
        "zones": []
    },
    "Souk El Arbaa du Gharb": {
        "bbox": "34.68,-6.05,34.78,-5.95",
        "region": "Rabat-Salé-Kénitra",
        "population": 69265,
        "zones": []
    },
    "Sidi Taibi": {
        "bbox": "34.28,-6.68,34.38,-6.58",
        "region": "Rabat-Salé-Kénitra",
        "population": 19979,
        "zones": []
    },
    "Sidi Allal El Bahraoui": {
        "bbox": "34.08,-6.48,34.18,-6.38",
        "region": "Rabat-Salé-Kénitra",
        "population": 15299,
        "zones": []
    },
    "Ain El-Aouda": {
        "bbox": "33.80,-6.75,33.90,-6.65",
        "region": "Rabat-Salé-Kénitra",
        "population": 25105,
        "zones": []
    },
    "Rommani": {
        "bbox": "34.50,-5.98,34.60,-5.88",
        "region": "Rabat-Salé-Kénitra",
        "population": 12172,
        "zones": []
    },
    "Moulay Bousselham": {
        "bbox": "34.85,-6.33,34.95,-6.23",
        "region": "Rabat-Salé-Kénitra",
        "population": 5693,
        "zones": []
    },
    "Mehdia": {
        "bbox": "34.23,-6.68,34.33,-6.58",
        "region": "Rabat-Salé-Kénitra",
        "population": 16262,
        "zones": []
    },
    "Sidi Allal Tazi": {
        "bbox": "34.48,-6.30,34.58,-6.20",
        "region": "Rabat-Salé-Kénitra",
        "population": 3140,
        "zones": []
    },
    "Arbaoua": {
        "bbox": "34.90,-6.15,35.00,-6.05",
        "region": "Rabat-Salé-Kénitra",
        "population": 2333,
        "zones": []
    },
    "Had Kourt": {
        "bbox": "34.68,-5.83,34.78,-5.73",
        "region": "Rabat-Salé-Kénitra",
        "population": 5051,
        "zones": []
    },
    "Lalla Mimouna": {
        "bbox": "34.85,-6.08,34.95,-5.98",
        "region": "Rabat-Salé-Kénitra",
        "population": 12994,
        "zones": []
    },
    "Sidi Yahya El Gharb": {
        "bbox": "34.28,-6.33,34.38,-6.23",
        "region": "Rabat-Salé-Kénitra",
        "population": 31705,
        "zones": []
    },
    "Sidi Bouknadel": {
        "bbox": "34.10,-6.75,34.20,-6.65",
        "region": "Rabat-Salé-Kénitra",
        "population": 43593,
        "zones": []
    },
    "Mechra Bel Ksiri": {
        "bbox": "34.58,-5.95,34.68,-5.85",
        "region": "Rabat-Salé-Kénitra",
        "population": 31497,
        "zones": []
    },

    # ========================================================================
    # RÉGION: BÉNI MELLAL-KHÉNIFRA
    # ========================================================================
    "Béni Mellal": {
        "bbox": "32.30,-6.45,32.40,-6.30",
        "region": "Béni Mellal-Khénifra",
        "population": 192676,
        "zones": []
    },
    "Khénifra": {
        "bbox": "32.90,-5.75,33.00,-5.60",
        "region": "Béni Mellal-Khénifra",
        "population": 117510,
        "zones": []
    },
    "Khouribga": {
        "bbox": "32.85,-6.95,32.95,-6.85",
        "region": "Béni Mellal-Khénifra",
        "population": 166397,
        "zones": []
    },
    "Fquih Ben Salah": {
        "bbox": "32.48,-6.73,32.58,-6.63",
        "region": "Béni Mellal-Khénifra",
        "population": 82446,
        "zones": []
    },
    "Kasba Tadla": {
        "bbox": "32.58,-6.28,32.68,-6.18",
        "region": "Béni Mellal-Khénifra",
        "population": 40898,
        "zones": []
    },
    "Azilal": {
        "bbox": "31.93,-6.63,32.03,-6.53",
        "region": "Béni Mellal-Khénifra",
        "population": 27719,
        "zones": []
    },
    "Oued Zem": {
        "bbox": "32.83,-6.60,32.93,-6.50",
        "region": "Béni Mellal-Khénifra",
        "population": 83970,
        "zones": []
    },
    "Afourer": {
        "bbox": "32.28,-6.58,32.38,-6.48",
        "region": "Béni Mellal-Khénifra",
        "population": 11898,
        "zones": []
    },
    "Demnate": {
        "bbox": "31.70,-7.00,31.80,-6.90",
        "region": "Béni Mellal-Khénifra",
        "population": 23459,
        "zones": []
    },
    "Oulad Ayad": {
        "bbox": "32.23,-6.63,32.33,-6.53",
        "region": "Béni Mellal-Khénifra",
        "population": 21466,
        "zones": []
    },
    "Bzou": {
        "bbox": "32.38,-6.48,32.48,-6.38",
        "region": "Béni Mellal-Khénifra",
        "population": 4323,
        "zones": []
    },
    "Sidi Jaber": {
        "bbox": "32.48,-6.48,32.58,-6.38",
        "region": "Béni Mellal-Khénifra",
        "population": 4693,
        "zones": []
    },
    "Lakhsas": {
        "bbox": "32.10,-7.03,32.20,-6.93",
        "region": "Béni Mellal-Khénifra",
        "population": 4194,
        "zones": []
    },
    "El Ksiba": {
        "bbox": "32.58,-5.93,32.68,-5.83",
        "region": "Béni Mellal-Khénifra",
        "population": 18481,
        "zones": []
    },
    "Ben Ahmed": {
        "bbox": "33.10,-7.20,33.20,-7.10",
        "region": "Béni Mellal-Khénifra",
        "population": 21361,
        "zones": []
    },
    "Aghbala": {
        "bbox": "32.50,-5.93,32.60,-5.83",
        "region": "Béni Mellal-Khénifra",
        "population": 6300,
        "zones": []
    },
    "Aguelmous": {
        "bbox": "33.00,-5.43,33.10,-5.33",
        "region": "Béni Mellal-Khénifra",
        "population": 11390,
        "zones": []
    },
    "Ouaouizeght": {
        "bbox": "32.55,-6.58,32.65,-6.48",
        "region": "Béni Mellal-Khénifra",
        "population": 8940,
        "zones": []
    },
    "Boumia": {
        "bbox": "32.88,-5.63,32.98,-5.53",
        "region": "Béni Mellal-Khénifra",
        "population": 12444,
        "zones": []
    },
    "Ait Ishaq": {
        "bbox": "32.63,-6.88,32.73,-6.78",
        "region": "Béni Mellal-Khénifra",
        "population": 11806,
        "zones": []
    },
    "Amalou Ighriben": {
        "bbox": "32.80,-6.48,32.90,-6.38",
        "region": "Béni Mellal-Khénifra",
        "population": 28933,
        "zones": []
    },
    "Ben Yakhlef": {
        "bbox": "33.05,-7.05,33.15,-6.95",
        "region": "Béni Mellal-Khénifra",
        "population": 11490,
        "zones": []
    },
    "Zaouiat Cheikh": {
        "bbox": "32.63,-6.78,32.73,-6.68",
        "region": "Béni Mellal-Khénifra",
        "population": 22728,
        "zones": []
    },

    # ========================================================================
    # RÉGION: CASABLANCA-SETTAT
    # ========================================================================
    "Casablanca": {
        "bbox": "33.45,-7.75,33.65,-7.45",
        "region": "Casablanca-Settat",
        "population": 3359818,
        "zones": [
            {"name": "Centre-Ville", "bbox": "33.593,-7.630,33.600,-7.610"},
            {"name": "Maarif", "bbox": "33.575,-7.650,33.590,-7.630"},
            {"name": "Ain Diab", "bbox": "33.570,-7.680,33.580,-7.650"},
            {"name": "Anfa", "bbox": "33.590,-7.670,33.610,-7.640"},
            {"name": "Hay Hassani", "bbox": "33.560,-7.650,33.580,-7.620"},
            {"name": "Sidi Bernoussi", "bbox": "33.610,-7.550,33.630,-7.520"},
            {"name": "Ain Sebaa", "bbox": "33.600,-7.540,33.620,-7.500"},
            {"name": "Bouskoura", "bbox": "33.450,-7.650,33.480,-7.600"}
        ]
    },
    "Mohammedia": {
        "bbox": "33.65,-7.43,33.75,-7.33",
        "region": "Casablanca-Settat",
        "population": 188619,
        "zones": []
    },
    "Settat": {
        "bbox": "32.95,-7.70,33.05,-7.60",
        "region": "Casablanca-Settat",
        "population": 142250,
        "zones": []
    },
    "El Jadida": {
        "bbox": "33.20,-8.55,33.30,-8.45",
        "region": "Casablanca-Settat",
        "population": 194934,
        "zones": []
    },
    "Berrechid": {
        "bbox": "33.23,-7.60,33.33,-7.50",
        "region": "Casablanca-Settat",
        "population": 89830,
        "zones": []
    },
    "Azemmour": {
        "bbox": "33.25,-8.35,33.35,-8.25",
        "region": "Casablanca-Settat",
        "population": 36722,
        "zones": []
    },
    "Ben Slimane": {
        "bbox": "33.58,-7.15,33.68,-7.05",
        "region": "Casablanca-Settat",
        "population": 46478,
        "zones": []
    },
    "Sidi Bennour": {
        "bbox": "32.63,-8.43,32.73,-8.33",
        "region": "Casablanca-Settat",
        "population": 39593,
        "zones": []
    },
    "Bouznika": {
        "bbox": "33.78,-7.18,33.88,-7.08",
        "region": "Casablanca-Settat",
        "population": 27028,
        "zones": []
    },
    "Bejaad": {
        "bbox": "32.80,-7.50,32.90,-7.40",
        "region": "Casablanca-Settat",
        "population": 40513,
        "zones": []
    },
    "Bouskoura": {
        "bbox": "33.43,-7.65,33.53,-7.55",
        "region": "Casablanca-Settat",
        "population": 92259,
        "zones": []
    },
    "Mediouna": {
        "bbox": "33.45,-7.50,33.55,-7.40",
        "region": "Casablanca-Settat",
        "population": 14712,
        "zones": []
    },
    "Nouaceur": {
        "bbox": "33.35,-7.58,33.45,-7.48",
        "region": "Casablanca-Settat",
        "population": 12696,
        "zones": []
    },
    "Bir Jdid": {
        "bbox": "33.33,-7.53,33.43,-7.43",
        "region": "Casablanca-Settat",
        "population": 15267,
        "zones": []
    },
    "Deroua": {
        "bbox": "33.33,-7.48,33.43,-7.38",
        "region": "Casablanca-Settat",
        "population": 10373,
        "zones": []
    },
    "Oualidia": {
        "bbox": "32.73,-9.05,32.83,-8.95",
        "region": "Casablanca-Settat",
        "population": 5826,
        "zones": []
    },
    "El Borouj": {
        "bbox": "32.50,-6.70,32.60,-6.60",
        "region": "Casablanca-Settat",
        "population": 16222,
        "zones": []
    },
    "El Gara": {
        "bbox": "33.45,-7.55,33.55,-7.45",
        "region": "Casablanca-Settat",
        "population": 18070,
        "zones": []
    },
    "Jorf": {
        "bbox": "33.00,-8.50,33.10,-8.40",
        "region": "Casablanca-Settat",
        "population": 12135,
        "zones": []
    },
    "Loulad": {
        "bbox": "32.85,-8.48,32.95,-8.38",
        "region": "Casablanca-Settat",
        "population": 5025,
        "zones": []
    },
    "Zemamra": {
        "bbox": "32.63,-8.68,32.73,-8.58",
        "region": "Casablanca-Settat",
        "population": 11896,
        "zones": []
    },
    "Souk Sebt Oulad Nemma": {
        "bbox": "32.93,-7.00,33.03,-6.90",
        "region": "Casablanca-Settat",
        "population": 51049,
        "zones": []
    },
    "Laattaouia": {
        "bbox": "32.53,-7.33,32.63,-7.23",
        "region": "Casablanca-Settat",
        "population": 20237,
        "zones": []
    },
    "Ain Harrouda": {
        "bbox": "33.63,-7.48,33.73,-7.38",
        "region": "Casablanca-Settat",
        "population": 41853,
        "zones": []
    },
    "Tit Mellil": {
        "bbox": "33.55,-7.48,33.65,-7.38",
        "region": "Casablanca-Settat",
        "population": 11710,
        "zones": []
    },
    "Karia (Casa)": {
        "bbox": "33.50,-7.55,33.60,-7.45",
        "region": "Casablanca-Settat",
        "population": 5000,
        "zones": []
    },
    "Boulanouare": {
        "bbox": "32.75,-6.95,32.85,-6.85",
        "region": "Casablanca-Settat",
        "population": 10469,
        "zones": []
    },
    "Oulad Abbou": {
        "bbox": "32.88,-8.38,32.98,-8.28",
        "region": "Casablanca-Settat",
        "population": 10748,
        "zones": []
    },
    "Oulad Frej": {
        "bbox": "32.98,-7.48,33.08,-7.38",
        "region": "Casablanca-Settat",
        "population": 10387,
        "zones": []
    },
    "Oulad Said": {
        "bbox": "32.75,-8.55,32.85,-8.45",
        "region": "Casablanca-Settat",
        "population": 2396,
        "zones": []
    },
    "Sidi Rahhal": {
        "bbox": "33.20,-7.48,33.30,-7.38",
        "region": "Casablanca-Settat",
        "population": 6352,
        "zones": []
    },

    # ========================================================================
    # RÉGION: MARRAKECH-SAFI
    # ========================================================================
    "Marrakech": {
        "bbox": "31.53,-8.10,31.70,-7.90",
        "region": "Marrakech-Safi",
        "population": 928850,
        "zones": [
            {"name": "Médina", "bbox": "31.620,-8.020,31.640,-7.980"},
            {"name": "Guéliz", "bbox": "31.630,-8.030,31.650,-8.000"},
            {"name": "Hivernage", "bbox": "31.610,-8.030,31.630,-8.000"},
            {"name": "Agdal", "bbox": "31.590,-8.020,31.620,-7.980"}
        ]
    },
    "Safi": {
        "bbox": "32.25,-9.30,32.35,-9.20",
        "region": "Marrakech-Safi",
        "population": 308508,
        "zones": []
    },
    "Essaouira": {
        "bbox": "31.45,-9.85,31.55,-9.75",
        "region": "Marrakech-Safi",
        "population": 77966,
        "zones": []
    },
    "Youssoufia": {
        "bbox": "32.23,-8.55,32.33,-8.45",
        "region": "Marrakech-Safi",
        "population": 64518,
        "zones": []
    },
    "Chichaoua": {
        "bbox": "31.50,-8.78,31.60,-8.68",
        "region": "Marrakech-Safi",
        "population": 15657,
        "zones": []
    },
    "Kelaat Sraghna": {
        "bbox": "32.03,-7.43,32.13,-7.33",
        "region": "Marrakech-Safi",
        "population": 68694,
        "zones": []
    },
    "Ben Guerir": {
        "bbox": "32.20,-7.98,32.30,-7.88",
        "region": "Marrakech-Safi",
        "population": 62872,
        "zones": []
    },
    "Tameslohte": {
        "bbox": "31.48,-8.05,31.58,-7.95",
        "region": "Marrakech-Safi",
        "population": 6346,
        "zones": []
    },
    "Sidi Rahal": {
        "bbox": "31.63,-8.08,31.73,-7.98",
        "region": "Marrakech-Safi",
        "population": 8140,
        "zones": []
    },
    "Ait Ourir": {
        "bbox": "31.55,-7.68,31.65,-7.58",
        "region": "Marrakech-Safi",
        "population": 20005,
        "zones": []
    },
    "Tamallalt": {
        "bbox": "31.50,-8.15,31.60,-8.05",
        "region": "Marrakech-Safi",
        "population": 12212,
        "zones": []
    },
    "Skhour Rehamna": {
        "bbox": "32.33,-8.08,32.43,-7.98",
        "region": "Marrakech-Safi",
        "population": 4352,
        "zones": []
    },
    "Imintanoute": {
        "bbox": "31.20,-8.88,31.30,-8.78",
        "region": "Marrakech-Safi",
        "population": 17067,
        "zones": []
    },
    "Jamaat Shaim": {
        "bbox": "32.50,-9.08,32.60,-8.98",
        "region": "Marrakech-Safi",
        "population": 15325,
        "zones": []
    },
    "Sebt Gzoula": {
        "bbox": "31.43,-9.43,31.53,-9.33",
        "region": "Marrakech-Safi",
        "population": 13943,
        "zones": []
    },
    "Oulad Berhil": {
        "bbox": "30.53,-9.18,30.63,-9.08",
        "region": "Marrakech-Safi",
        "population": 15369,
        "zones": []
    },
    "Smimou": {
        "bbox": "31.63,-9.73,31.73,-9.63",
        "region": "Marrakech-Safi",
        "population": 2675,
        "zones": []
    },
    "Tamanar": {
        "bbox": "31.00,-9.68,31.10,-9.58",
        "region": "Marrakech-Safi",
        "population": 9984,
        "zones": []
    },
    "Lqliaa": {
        "bbox": "33.48,-7.38,33.58,-7.28",
        "region": "Marrakech-Safi",
        "population": 47837,
        "zones": []
    },
    "Echemmaia": {
        "bbox": "33.53,-7.65,33.63,-7.55",
        "region": "Marrakech-Safi",
        "population": 21859,
        "zones": []
    },
    "El Hanchane": {
        "bbox": "32.43,-9.08,32.53,-8.98",
        "region": "Marrakech-Safi",
        "population": 4698,
        "zones": []
    },
    "Talmest": {
        "bbox": "31.03,-9.18,31.13,-9.08",
        "region": "Marrakech-Safi",
        "population": 4133,
        "zones": []
    },
    "Ghmate": {
        "bbox": "31.53,-7.73,31.63,-7.63",
        "region": "Marrakech-Safi",
        "population": 867,
        "zones": []
    },
    "Lalla Takarkoust": {
        "bbox": "31.40,-8.08,31.50,-7.98",
        "region": "Marrakech-Safi",
        "population": 3348,
        "zones": []
    },
    "Sidi Bouabdellah": {
        "bbox": "31.55,-8.03,31.65,-7.93",
        "region": "Marrakech-Safi",
        "population": 5000,
        "zones": []
    },
    "Aoulouz": {
        "bbox": "30.68,-8.20,30.78,-8.10",
        "region": "Marrakech-Safi",
        "population": 18518,
        "zones": []
    },
    "Amizmiz": {
        "bbox": "31.18,-8.28,31.28,-8.18",
        "region": "Marrakech-Safi",
        "population": 13711,
        "zones": []
    },
    "Tahannaout": {
        "bbox": "31.35,-7.95,31.45,-7.85",
        "region": "Marrakech-Safi",
        "population": 29562,
        "zones": []
    },

    # ========================================================================
    # RÉGION: DRÂA-TAFILALET
    # ========================================================================
    "Errachidia": {
        "bbox": "31.88,-4.50,31.98,-4.40",
        "region": "Drâa-Tafilalet",
        "population": 92374,
        "zones": []
    },
    "Ouarzazate": {
        "bbox": "30.88,-6.98,30.98,-6.88",
        "region": "Drâa-Tafilalet",
        "population": 71067,
        "zones": []
    },
    "Zagora": {
        "bbox": "30.28,-5.88,30.38,-5.78",
        "region": "Drâa-Tafilalet",
        "population": 34851,
        "zones": []
    },
    "Tinghir": {
        "bbox": "31.48,-5.58,31.58,-5.48",
        "region": "Drâa-Tafilalet",
        "population": 36391,
        "zones": []
    },
    "Midelt": {
        "bbox": "32.63,-4.78,32.73,-4.68",
        "region": "Drâa-Tafilalet",
        "population": 44781,
        "zones": []
    },
    "Erfoud": {
        "bbox": "31.40,-4.30,31.50,-4.20",
        "region": "Drâa-Tafilalet",
        "population": 23637,
        "zones": []
    },
    "Rissani": {
        "bbox": "31.28,-4.28,31.38,-4.18",
        "region": "Drâa-Tafilalet",
        "population": 20469,
        "zones": []
    },
    "Goulmima": {
        "bbox": "31.68,-4.98,31.78,-4.88",
        "region": "Drâa-Tafilalet",
        "population": 16593,
        "zones": []
    },
    "Tazarine": {
        "bbox": "30.58,-5.73,30.68,-5.63",
        "region": "Drâa-Tafilalet",
        "population": 3072,
        "zones": []
    },
    "Alnif": {
        "bbox": "31.08,-5.18,31.18,-5.08",
        "region": "Drâa-Tafilalet",
        "population": 3072,
        "zones": []
    },
    "Agdz": {
        "bbox": "30.68,-6.48,30.78,-6.38",
        "region": "Drâa-Tafilalet",
        "population": 7951,
        "zones": []
    },
    "Boudnib": {
        "bbox": "31.98,-3.65,32.08,-3.55",
        "region": "Drâa-Tafilalet",
        "population": 9867,
        "zones": []
    },
    "Tinejdad": {
        "bbox": "31.50,-5.03,31.60,-4.93",
        "region": "Drâa-Tafilalet",
        "population": 7494,
        "zones": []
    },
    "Er-Rich": {
        "bbox": "32.33,-4.48,32.43,-4.38",
        "region": "Drâa-Tafilalet",
        "population": 21100,
        "zones": []
    },
    "Zaida": {
        "bbox": "32.90,-4.95,33.00,-4.85",
        "region": "Drâa-Tafilalet",
        "population": 4968,
        "zones": []
    },
    "Moulay Ali Cherif": {
        "bbox": "31.43,-4.28,31.53,-4.18",
        "region": "Drâa-Tafilalet",
        "population": 20469,
        "zones": []
    },
    "Aoufous": {
        "bbox": "31.63,-4.03,31.73,-3.93",
        "region": "Drâa-Tafilalet",
        "population": 1272,
        "zones": []
    },
    "Jorf El Melha": {
        "bbox": "31.73,-3.98,31.83,-3.88",
        "region": "Drâa-Tafilalet",
        "population": 20581,
        "zones": []
    },
    "Talsint": {
        "bbox": "32.53,-3.43,32.63,-3.33",
        "region": "Drâa-Tafilalet",
        "population": 7098,
        "zones": []
    },
    "Gourrama": {
        "bbox": "32.28,-4.70,32.38,-4.60",
        "region": "Drâa-Tafilalet",
        "population": 3987,
        "zones": []
    },
    "Ighoud": {
        "bbox": "31.08,-5.88,31.18,-5.78",
        "region": "Drâa-Tafilalet",
        "population": 1475,
        "zones": []
    },
    "Tounfite": {
        "bbox": "32.18,-5.13,32.28,-5.03",
        "region": "Drâa-Tafilalet",
        "population": 7278,
        "zones": []
    },
    "Assahrij": {
        "bbox": "31.48,-5.88,31.58,-5.78",
        "region": "Drâa-Tafilalet",
        "population": 1732,
        "zones": []
    },
    "Itzer": {
        "bbox": "31.68,-5.78,31.78,-5.68",
        "region": "Drâa-Tafilalet",
        "population": 5947,
        "zones": []
    },
    "Taznakht": {
        "bbox": "30.53,-7.23,30.63,-7.13",
        "region": "Drâa-Tafilalet",
        "population": 6185,
        "zones": []
    },
    "Tamegroute": {
        "bbox": "30.28,-5.68,30.38,-5.58",
        "region": "Drâa-Tafilalet",
        "population": 21600,
        "zones": []
    },
    "Skoura": {
        "bbox": "31.05,-6.58,31.15,-6.48",
        "region": "Drâa-Tafilalet",
        "population": 2808,
        "zones": []
    },
    "Kelaat M'gouna": {
        "bbox": "31.23,-6.08,31.33,-5.98",
        "region": "Drâa-Tafilalet",
        "population": 14190,
        "zones": []
    },
    "Boumalne Dades": {
        "bbox": "31.38,-6.00,31.48,-5.90",
        "region": "Drâa-Tafilalet",
        "population": 11179,
        "zones": []
    },

    # ========================================================================
    # RÉGION: SOUSS-MASSA
    # ========================================================================
    "Agadir": {
        "bbox": "30.35,-9.65,30.50,-9.50",
        "region": "Souss-Massa",
        "population": 421844,
        "zones": [
            {"name": "Centre", "bbox": "30.415,-9.610,30.435,-9.580"},
            {"name": "Founty", "bbox": "30.395,-9.640,30.420,-9.610"},
            {"name": "Talborjt", "bbox": "30.435,-9.610,30.460,-9.580"}
        ]
    },
    "Inezgane": {
        "bbox": "30.33,-9.55,30.43,-9.45",
        "region": "Souss-Massa",
        "population": 112753,
        "zones": []
    },
    "Ait Melloul": {
        "bbox": "30.30,-9.53,30.40,-9.43",
        "region": "Souss-Massa",
        "population": 130370,
        "zones": []
    },
    "Taroudant": {
        "bbox": "30.43,-8.93,30.53,-8.83",
        "region": "Souss-Massa",
        "population": 80149,
        "zones": []
    },
    "Tiznit": {
        "bbox": "29.65,-9.80,29.75,-9.70",
        "region": "Souss-Massa",
        "population": 74699,
        "zones": []
    },
    "Ouled Teima": {
        "bbox": "30.38,-9.23,30.48,-9.13",
        "region": "Souss-Massa",
        "population": 66183,
        "zones": []
    },
    "Biougra": {
        "bbox": "30.20,-9.35,30.30,-9.25",
        "region": "Souss-Massa",
        "population": 25928,
        "zones": []
    },
    "Aourir": {
        "bbox": "30.48,-9.63,30.58,-9.53",
        "region": "Souss-Massa",
        "population": 21810,
        "zones": []
    },
    "Tafraout": {
        "bbox": "29.70,-9.00,29.80,-8.90",
        "region": "Souss-Massa",
        "population": 4931,
        "zones": []
    },
    "Massa": {
        "bbox": "30.00,-9.78,30.10,-9.68",
        "region": "Souss-Massa",
        "population": 8999,
        "zones": []
    },
    "Dcheira El Jihadia": {
        "bbox": "30.35,-9.55,30.45,-9.45",
        "region": "Souss-Massa",
        "population": 89367,
        "zones": []
    },
    "Taghazout": {
        "bbox": "30.53,-9.73,30.63,-9.63",
        "region": "Souss-Massa",
        "population": 5000,
        "zones": []
    },
    "Tamri": {
        "bbox": "30.70,-9.83,30.80,-9.73",
        "region": "Souss-Massa",
        "population": 3000,
        "zones": []
    },
    "Taliouine": {
        "bbox": "30.50,-7.93,30.60,-7.83",
        "region": "Souss-Massa",
        "population": 5844,
        "zones": []
    },
    "Akka": {
        "bbox": "29.35,-7.93,29.45,-7.83",
        "region": "Souss-Massa",
        "population": 7102,
        "zones": []
    },
    "Bouzthate": {
        "bbox": "30.08,-9.43,30.18,-9.33",
        "region": "Souss-Massa",
        "population": 1329,
        "zones": []
    },
    "Ait Baha (Souss)": {
        "bbox": "30.08,-9.18,30.18,-9.08",
        "region": "Souss-Massa",
        "population": 4767,
        "zones": []
    },
    "Irherm": {
        "bbox": "29.68,-9.63,29.78,-9.53",
        "region": "Souss-Massa",
        "population": 4624,
        "zones": []
    },
    "Sebt El Guerdane": {
        "bbox": "30.40,-9.00,30.50,-8.90",
        "region": "Souss-Massa",
        "population": 9222,
        "zones": []
    },
    "Oum El Guerdane": {
        "bbox": "30.45,-8.95,30.55,-8.85",
        "region": "Souss-Massa",
        "population": 9222,
        "zones": []
    },
    "Tarsouat": {
        "bbox": "30.55,-8.88,30.65,-8.78",
        "region": "Souss-Massa",
        "population": 3000,
        "zones": []
    },
    "Tifnite": {
        "bbox": "30.15,-9.23,30.25,-9.13",
        "region": "Souss-Massa",
        "population": 2000,
        "zones": []
    },
    "Imourane": {
        "bbox": "30.28,-9.28,30.38,-9.18",
        "region": "Souss-Massa",
        "population": 5000,
        "zones": []
    },

    # ========================================================================
    # RÉGION: GUELMIM-OUED NOUN
    # ========================================================================
    "Guelmim": {
        "bbox": "28.95,-10.15,29.05,-10.05",
        "region": "Guelmim-Oued Noun",
        "population": 118318,
        "zones": []
    },
    "Tan-Tan": {
        "bbox": "28.40,-11.15,28.50,-11.05",
        "region": "Guelmim-Oued Noun",
        "population": 60698,
        "zones": []
    },
    "Sidi Ifni": {
        "bbox": "29.35,-10.20,29.45,-10.10",
        "region": "Guelmim-Oued Noun",
        "population": 20051,
        "zones": []
    },
    "Assa": {
        "bbox": "28.58,-9.43,28.68,-9.33",
        "region": "Guelmim-Oued Noun",
        "population": 12905,
        "zones": []
    },
    "Tata": {
        "bbox": "29.73,-7.98,29.83,-7.88",
        "region": "Guelmim-Oued Noun",
        "population": 15239,
        "zones": []
    },
    "Bouizakarne": {
        "bbox": "29.18,-9.78,29.28,-9.68",
        "region": "Guelmim-Oued Noun",
        "population": 11982,
        "zones": []
    },
    "Foum Zguid": {
        "bbox": "30.08,-6.88,30.18,-6.78",
        "region": "Guelmim-Oued Noun",
        "population": 9630,
        "zones": []
    },
    "Taghjijt": {
        "bbox": "29.48,-9.73,29.58,-9.63",
        "region": "Guelmim-Oued Noun",
        "population": 6983,
        "zones": []
    },
    "Ifrane Atlas Saghir": {
        "bbox": "29.38,-10.08,29.48,-9.98",
        "region": "Guelmim-Oued Noun",
        "population": 11962,
        "zones": []
    },
    "Ait Baha (Guelmim)": {
        "bbox": "29.50,-9.90,29.60,-9.80",
        "region": "Guelmim-Oued Noun",
        "population": 3000,
        "zones": []
    },
    "Abaynou": {
        "bbox": "28.88,-9.53,28.98,-9.43",
        "region": "Guelmim-Oued Noun",
        "population": 3000,
        "zones": []
    },
    "Zag": {
        "bbox": "28.00,-9.28,28.10,-9.18",
        "region": "Guelmim-Oued Noun",
        "population": 12653,
        "zones": []
    },

    # ========================================================================
    # RÉGION: LAÂYOUNE-SAKIA EL HAMRA
    # ========================================================================
    "Laâyoune": {
        "bbox": "27.10,-13.25,27.20,-13.15",
        "region": "Laâyoune-Sakia El Hamra",
        "population": 217732,
        "zones": []
    },
    "Boujdour": {
        "bbox": "26.08,-14.53,26.18,-14.43",
        "region": "Laâyoune-Sakia El Hamra",
        "population": 36843,
        "zones": []
    },
    "Smara": {
        "bbox": "26.70,-11.70,26.80,-11.60",
        "region": "Laâyoune-Sakia El Hamra",
        "population": 40347,
        "zones": []
    },
    "Tarfaya": {
        "bbox": "27.90,-12.98,28.00,-12.88",
        "region": "Laâyoune-Sakia El Hamra",
        "population": 5615,
        "zones": []
    },
    "El Marsa": {
        "bbox": "26.58,-13.08,26.68,-12.98",
        "region": "Laâyoune-Sakia El Hamra",
        "population": 10229,
        "zones": []
    },

    # ========================================================================
    # RÉGION: DAKHLA-OUED ED-DAHAB
    # ========================================================================
    "Dakhla": {
        "bbox": "23.65,-15.98,23.75,-15.88",
        "region": "Dakhla-Oued Ed-Dahab",
        "population": 106277,
        "zones": []
    },
    "Aousserd": {
        "bbox": "22.55,-14.38,22.65,-14.28",
        "region": "Dakhla-Oued Ed-Dahab",
        "population": 3000,
        "zones": []
    },
    "Lagouira": {
        "bbox": "21.35,-17.05,21.45,-16.95",
        "region": "Dakhla-Oued Ed-Dahab",
        "population": 3726,
        "zones": []
    }
}

# ============================================================================
# LISTE DES VILLES PAR RÉGION (générée automatiquement)
# ============================================================================

REGION_CITIES = {
    region: [city for city, data in CITIES.items() if data["region"] == region]
    for region in REGIONS.keys()
}

# ============================================================================
# FONCTIONS UTILITAIRES
# ============================================================================

def get_all_zones():
    """Retourne toutes les zones (régions + villes)"""
    zones = {}
    
    # Ajouter toutes les régions
    for region_name, region_data in REGIONS.items():
        zones[f"Région: {region_name}"] = {
            "type": "region",
            "name": region_name,
            "bbox": region_data["bbox"],
            "description": region_data["description"],
            "output_file": f"points_vente_{region_name.lower().replace(' ', '_').replace('-', '_').replace("'", '')}_complet.csv"
        }
    
    # Ajouter toutes les villes
    for city_name, city_data in CITIES.items():
        zones[f"Ville: {city_name}"] = {
            "type": "city",
            "name": city_name,
            "bbox": city_data["bbox"],
            "region": city_data["region"],
            "population": city_data.get("population", 0),
            "output_file": f"points_vente_{city_name.lower().replace(' ', '_').replace('-', '_').replace("'", '')}_complet.csv"
        }
        
        # Ajouter les sous-zones de la ville si disponibles
        if city_data.get("zones"):
            for subzone in city_data["zones"]:
                zones[f"  └─ {city_name} - {subzone['name']}"] = {
                    "type": "subzone",
                    "city": city_name,
                    "name": subzone["name"],
                    "bbox": subzone["bbox"],
                    "output_file": f"points_vente_{city_name.lower().replace(' ', '_')}_{subzone['name'].lower().replace(' ', '_')}_complet.csv"
                }
    
    return zones


def get_cities_by_region(region_name):
    """Retourne la liste des villes pour une région"""
    return REGION_CITIES.get(region_name, [])


def get_bbox_from_string(bbox_string):
    """Convertit une chaîne bbox en tuple (lat_min, lon_min, lat_max, lon_max)"""
    parts = bbox_string.split(',')
    return tuple(map(float, parts))


def format_bbox_for_overpass(lat_min, lon_min, lat_max, lon_max):
    """Formate les coordonnées pour l'API Overpass"""
    return f"{lat_min},{lon_min},{lat_max},{lon_max}"


def get_zones_by_type(zone_type):
    """
    Récupère les zones par type
    zone_type: 'region', 'city', 'subzone', ou 'all'
    """
    all_zones = get_all_zones()
    if zone_type == 'all':
        return all_zones
    return {k: v for k, v in all_zones.items() if v['type'] == zone_type}


def get_zone_by_name(zone_name):
    """Récupère une zone spécifique par son nom"""
    all_zones = get_all_zones()
    for key, zone_data in all_zones.items():
        if zone_data['name'] == zone_name:
            return zone_data
    return None


def get_morocco_full_bbox():
    """Retourne le bbox complet du Maroc"""
    return "27.5,-17.0,36.0,-1.0"


# ============================================================================
# STATISTIQUES
# ============================================================================

def get_statistics():
    """Retourne les statistiques du fichier de configuration"""
    return {
        "total_regions": len(REGIONS),
        "total_cities": len(CITIES),
        "cities_per_region": {region: len(cities) for region, cities in REGION_CITIES.items()},
        "total_zones": sum(len(city_data.get("zones", [])) for city_data in CITIES.values())
    }


# ============================================================================
# CONFIGURATION DE SCRAPING
# ============================================================================

SCRAPING_CONFIG = {
    "timeout": 120,  # secondes
    "retry_attempts": 3,
    "retry_delay": 5,  # secondes
    "rate_limit_delay": 2,  # délai entre requêtes
    "batch_size": 5,  # nombre de zones à scraper en parallèle
}


# ============================================================================
# EXPORT ET TESTS
# ============================================================================

if __name__ == "__main__":
    # Test des fonctions
    print("=" * 80)
    print("CONFIGURATION DES ZONES DU MAROC")
    print("=" * 80)
    
    stats = get_statistics()
    print(f"\n📊 STATISTIQUES:")
    print(f"   • Régions: {stats['total_regions']}")
    print(f"   • Villes: {stats['total_cities']}")
    print(f"   • Sous-zones: {stats['total_zones']}")
    
    print(f"\n📍 VILLES PAR RÉGION:")
    for region, count in stats['cities_per_region'].items():
        print(f"   • {region}: {count} villes")
    
    print("\n✅ Configuration chargée avec succès!")
