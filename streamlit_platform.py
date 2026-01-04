import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit_authenticator as stauth
import yaml
from yaml.loader import SafeLoader
import time

# Safe import des zones; fallback si indisponible
try:
    from morocco_zones_config import REGIONS, CITIES, REGION_CITIES, SCRAPING_CONFIG, get_cities_by_region, get_all_zones
except Exception:
    REGIONS, CITIES, REGION_CITIES, SCRAPING_CONFIG = {}, {}, {}, {}
    def get_cities_by_region(_):
        return []
    def get_all_zones():
        return []

# --- Configuration de la page ---
st.set_page_config(
    page_title="DataSight - Plateforme Intelligente",
    page_icon="public/icon-192.png",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS Premium / Shadcn-like style ---
st.markdown("""
<style>
    /* Import fonts */
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap');

    /* Global Typography */
    html, body, [class*="css"] {
        font-family: 'Space Grotesk', sans-serif;
        color: #222222;
    }

    /* Main background */
    .stApp {
        background-color: #f8fafc;
    }

    /* --- LOGIN FORM FIXES --- */
    
    /* Target the container where the login form lives */
    div[data-testid="stForm"] {
        background-color: white;
        border: 1px solid #e2e8f0;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1);
        padding: 2.5rem;
        border-radius: 16px;
    }

    /* Force all headings and labels inside the app to be dark */
    h1, h2, h3, h4, h5, h6, .stMarkdown, p, label, .stTextInput > label, div[data-testid="stMarkdownContainer"] p {
        color: #222222 !important;
    }
    
    /* Headings with primary color accent */
    h1, h2, h3 {
        font-weight: 700 !important;
        letter-spacing: -0.02em;
    }

    /* Specifically target the "Login" title if it's rendered as a heading */
    div[data-testid="stForm"] h1, 
    div[data-testid="stForm"] h2,
    div[data-testid="stForm"] h3 {
        color: #2a7ae2 !important; 
    }

    /* Fix Input Labels */
    .stTextInput label {
        color: #475569 !important;
        font-weight: 600;
        font-size: 0.9rem;
    }

    /* Fix Input Fields */
    .stTextInput input {
        color: #222222;
        background-color: #ffffff;
        border: 2px solid #e2e8f0;
        border-radius: 8px;
        padding: 0.5rem;
    }
    .stTextInput input:focus {
        border-color: #2a7ae2;
        box-shadow: 0 0 0 3px rgba(42, 122, 226, 0.1);
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
    }
    
    /* Metrics */
    .metric-container {
        background-color: white;
        padding: 24px;
        border-radius: 16px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        transition: transform 0.2s ease-in-out;
    }
    .metric-container:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        border-color: #2a7ae2;
    }
    .metric-label {
        color: #64748b !important;
        font-weight: 500;
        font-size: 0.9rem;
        margin-bottom: 4px;
    }
    .metric-value {
        color: #2a7ae2 !important;
        font-weight: 700;
        font-size: 1.8rem;
    }

    /* Warning/Error Messages */
    .stAlert {
        background-color: #fef2f2;
        border: 1px solid #fecaca;
        border-radius: 12px;
    }
    .stAlert div[data-testid="stMarkdownContainer"] {
        color: #991b1b !important;
    }

    /* Buttons */
    .stButton button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
        font-weight: 600;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        transition: all 0.2s;
    }
    .stButton button:hover {
        transform: scale(1.02);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }

    /* Dataframes */
    [data-testid="stDataFrame"] {
        border-radius: 12px;
        overflow: hidden;
        border: 1px solid #e2e8f0;
    }
    
    /* Styled Containers (replacing custom divs) */
    [data-testid="stVerticalBlockBorderWrapper"] > div {
        background-color: white;
        border-radius: 16px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        padding: 1rem;
    }

</style>
""", unsafe_allow_html=True)

# --- Fonction de chargement des données ---
def get_available_data_files():
    """Liste tous les fichiers CSV disponibles dans le dossier data/"""
    from pathlib import Path
    
    data_dir = Path("data")
    if not data_dir.exists():
        return []
    
    csv_files = list(data_dir.glob("points_vente_*_complet.csv"))
    
    # Extraire les noms propres (ville/région) depuis les noms de fichiers
    file_info = []
    for file in csv_files:
        zone_name = file.stem.replace("points_vente_", "").replace("_complet", "")
        # Capitaliser et remplacer les tirets par espaces pour l'affichage
        display_name = zone_name.replace("-", " ").replace("_", " ").title()
        file_info.append({
            'file': str(file),  # Convertir Path en string pour éviter les erreurs
            'zone_name': zone_name,
            'display_name': display_name
        })
    
    return file_info

def load_selected_data(selected_option):
    """Charge les données selon la sélection: une zone spécifique ou toutes les zones"""
    from pathlib import Path
    
    file_info_list = get_available_data_files()
    
    if not file_info_list:
        empty_df = pd.DataFrame(columns=['Nom', 'Catégorie', 'Latitude', 'Longitude', 'Zone', 'Statut'])
        return empty_df, "Aucune donnée"
    
    try:
        if selected_option == "🌍 Toutes les zones":
            # Charger et concaténer tous les fichiers
            all_dfs = []
            for file_info in file_info_list:
                df = pd.read_csv(file_info['file'])
                # Ajouter colonne Zone si manquante
                if 'Zone' not in df.columns:
                    df['Zone'] = file_info['display_name']
                all_dfs.append(df)
            
            df = pd.concat(all_dfs, ignore_index=True)
            city_name = "Toutes les zones"
        else:
            # Charger le fichier sélectionné
            selected_file_info = next((f for f in file_info_list if f['display_name'] == selected_option), None)
            
            if not selected_file_info:
                empty_df = pd.DataFrame(columns=['Nom', 'Catégorie', 'Latitude', 'Longitude', 'Zone', 'Statut'])
                return empty_df, "Erreur"
            
            df = pd.read_csv(selected_file_info['file'])
            city_name = selected_file_info['display_name']
            
            # Ajouter colonne Zone si manquante
            if 'Zone' not in df.columns:
                df['Zone'] = city_name
        
        # Nettoyage basique
        if 'Latitude' in df.columns:
            df = df.dropna(subset=['Latitude', 'Longitude'])
        
        return df, city_name
        
    except Exception as e:
        st.error(f"Erreur de chargement: {e}")
        empty_df = pd.DataFrame(columns=['Nom', 'Catégorie', 'Latitude', 'Longitude', 'Zone', 'Statut'])
        return empty_df, "Erreur"

def load_data():
    """Fonction de compatibilité - charge les données par défaut (toutes les zones)"""
    return load_selected_data("🌍 Toutes les zones")

# --- Authentification ---
def setup_auth():
    # Configuration temporaire (normalement dans un fichier config.yaml sécurisé)
    config = {
        'credentials': {
            'usernames': {
                'admin': {
                    'name': 'Admin User',
                    'password': '123', # Mot de passe simple pour la démo
                    'email': 'admin@example.com',
                }
            }
        },
        'cookie': {
            'expiry_days': 30,
            'key': 'random_signature_key',
            'name': 'datasight_cookie',
        },
        'preauthorized': {'emails': []}
    }

    authenticator = stauth.Authenticate(
        config['credentials'],
        config['cookie']['name'],
        config['cookie']['key'],
        config['cookie']['expiry_days'],
        # preauthorized=config['preauthorized'] 
    )
    return authenticator

# --- Composants UI ---
def metric_card(title, value, delta=None, prefix="", subtitle=""):
    subtitle_html = f'<div style="color: #64748b; font-size: 0.75rem; margin-top: 4px;">{subtitle}</div>' if subtitle else ''
    delta_html = f'<div style="color: #10b981; font-size: 0.875rem; margin-top: 4px;">↑ {delta} cette semaine</div>' if delta else ''
    
    st.markdown(f"""
    <div class="metric-container">
        <div class="metric-label">{title}</div>
        <div class="metric-value">{prefix}{value}</div>
        {subtitle_html}
        {delta_html}
    </div>
    """, unsafe_allow_html=True)

def main():
    authenticator = setup_auth()
    
    # Login Widget
    try:
        authenticator.login()
    except Exception as e:
        st.error(e)

    if st.session_state["authentication_status"]:
        # --- APP PRINCIPALE APRES LOGIN ---
        
        # Sidebar
        with st.sidebar:
            # Branding pill
            # st.image("public/icon-512.png", use_container_width=True)
            st.markdown(
                """
                <div style="background:#2a7ae2;color:white;font-weight:700;padding:12px 16px;border-radius:12px;text-align:center;font-size:20px;letter-spacing:-0.02em;">
                    DataSight
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.write(f"Bienvenue, *{st.session_state['name']}*")
            
            # Bouton pour vider le cache
            if st.button("🔄 Actualiser les données", help="Vider le cache et recharger les données"):
                st.cache_data.clear()
                st.rerun()
            
            st.markdown("---")
            menu = st.radio("Navigation", ["Dashboard", "Explorateur de Données", "Carte Interactive", "💬 Assistant IA", "🧪 Labo - Scraping"], label_visibility="collapsed")
            
            st.markdown("### Filtres Globaux")
            df, city = load_data()
            
            # Filtres uniquement si des données existent
            if not df.empty and 'Zone' in df.columns:
                # Mapper zone -> région pour activer le filtre région
                zone_region_map = {city.lower(): region for region, cities in REGION_CITIES.items() for city in cities} if REGION_CITIES else {}
                zone_region_map.update({name.lower(): data.get('region') for name, data in CITIES.items()})
                # Enrichir à partir du df pour les zones non connues du catalogue
                df['Region'] = df['Zone'].astype(str).str.lower().map(zone_region_map)

                region_options = ["Toutes"] + sorted(REGIONS.keys())
                selected_region = st.selectbox("Région", region_options)

                # Liste des villes filtrée par région sélectionnée
                if selected_region != "Toutes":
                    region_cities = set(get_cities_by_region(selected_region)) if REGION_CITIES else set()
                    cities_in_data = set(df[df['Region'] == selected_region]['Zone'].dropna().unique().tolist())
                    city_options = ["Toutes"] + sorted(region_cities.union(cities_in_data))
                else:
                    city_options = ["Toutes"] + sorted(df['Zone'].dropna().unique().tolist())

                selected_city = st.selectbox("Ville", city_options)

                categories_list = sorted(df['Catégorie'].unique().tolist()) if 'Catégorie' in df.columns else []
                selected_cat = st.multiselect("Catégories", categories_list, default=[])
            else:
                st.info("🔍 Aucune donnée disponible. Lancez un scraping dans '🧪 Labo - Scraping'")
                selected_region = "Toutes"
                selected_city = "Toutes"
                selected_cat = []
            
            st.markdown("---")
            authenticator.logout('Déconnexion', 'sidebar')

        # Filtrage
        filtered_df = df.copy()
        if not df.empty:
            if 'Region' not in filtered_df.columns and 'Zone' in filtered_df.columns:
                zone_region_map = {city.lower(): region for region, cities in REGION_CITIES.items() for city in cities}
                zone_region_map.update({name.lower(): data.get('region') for name, data in CITIES.items()})
                filtered_df['Region'] = filtered_df['Zone'].astype(str).str.lower().map(zone_region_map)

            if 'Region' in filtered_df.columns and 'selected_region' in locals() and selected_region != "Toutes":
                filtered_df = filtered_df[filtered_df['Region'] == selected_region]
            if selected_city != "Toutes" and 'Zone' in filtered_df.columns:
                filtered_df = filtered_df[filtered_df['Zone'] == selected_city]
            if selected_cat and 'Catégorie' in filtered_df.columns:
                filtered_df = filtered_df[filtered_df['Catégorie'].isin(selected_cat)]

        # --- Contenu Principal ---
        if menu == "Dashboard":
            st.title("📊 Dashboard Commercial")
            st.markdown("Vue d'ensemble de l'activité et de la distribution des points de vente.")
            
            # Charger TOUTES les données globales
            available_files = get_available_data_files()
            
            if available_files:
                # Charger toutes les données (pas de sélecteur)
                dashboard_df, dashboard_city = load_selected_data("🌍 Toutes les zones")
                
                # Appliquer les filtres globaux (sidebar)
                dashboard_filtered = dashboard_df.copy()
                if not dashboard_df.empty:
                    # Ajouter la colonne Region si elle n'existe pas
                    if 'Region' not in dashboard_filtered.columns and 'Zone' in dashboard_filtered.columns:
                        zone_region_map = {city.lower(): region for region, cities in REGION_CITIES.items() for city in cities}
                        zone_region_map.update({name.lower(): data.get('region') for name, data in CITIES.items()})
                        dashboard_filtered['Region'] = dashboard_filtered['Zone'].astype(str).str.lower().map(zone_region_map)
                    
                    # Appliquer filtre de région
                    if selected_region != "Toutes" and 'Region' in dashboard_filtered.columns:
                        dashboard_filtered = dashboard_filtered[dashboard_filtered['Region'] == selected_region]
                    
                    # Appliquer filtre de ville
                    if selected_city != "Toutes" and 'Zone' in dashboard_filtered.columns:
                        dashboard_filtered = dashboard_filtered[dashboard_filtered['Zone'] == selected_city]
                    
                    # Appliquer filtre de catégories
                    if selected_cat and 'Catégorie' in dashboard_filtered.columns:
                        dashboard_filtered = dashboard_filtered[dashboard_filtered['Catégorie'].isin(selected_cat)]
                
                filtered_df = dashboard_filtered
                city = dashboard_city
            else:
                st.warning("🔍 Aucune donnée disponible. Lancez un scraping dans '🧪 Labo - Scraping' pour générer des données.")
                filtered_df = pd.DataFrame(columns=['Nom', 'Catégorie', 'Latitude', 'Longitude', 'Zone', 'Statut'])
                city = "Aucune donnée"
            
            if filtered_df.empty:
                st.warning("Aucune donnée disponible pour ces filtres. Changez la région, la ville ou les catégories pour afficher un résultat.")
            else:
                # Obtenir les vraies statistiques globales de TOUS les fichiers
                try:
                    from data_manager import get_global_stats
                    global_stats = get_global_stats()
                    total_zones_global = global_stats['total_zones']
                    total_points_global = global_stats['total_points']
                except:
                    total_zones_global = len(available_files) if available_files else 0
                    total_points_global = len(df)
                filtered_points = len(filtered_df)
                filtered_zones = filtered_df['Zone'].nunique() if 'Zone' in filtered_df.columns else 0
                filtered_categories = filtered_df['Catégorie'].nunique() if 'Catégorie' in filtered_df.columns else 0
                filtered_formel = len(filtered_df[filtered_df['Statut']=='Formel']) if 'Statut' in filtered_df.columns else 0
                pct = (filtered_formel/filtered_points*100) if filtered_points>0 else 0

                global_categories = dashboard_df['Catégorie'].nunique() if 'Catégorie' in dashboard_df.columns else 0
                global_formel = len(dashboard_df[dashboard_df['Statut']=='Formel']) if 'Statut' in dashboard_df.columns else 0
                global_pct = (global_formel/len(dashboard_df)*100) if not dashboard_df.empty else 0

                st.markdown("### Résumé de la sélection")
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    metric_card("Points filtrés", f"{filtered_points:,}", subtitle=f"{selected_region} / {selected_city}")
                with col2:
                    metric_card("Taux de Formalité", f"{pct:.1f}%", subtitle="Sélection actuelle")
                with col3:
                    metric_card("Zones visibles", f"{filtered_zones}", subtitle="Toutes les zones du filtre")
                with col4:
                    metric_card("Catégories", filtered_categories, subtitle="dans la sélection")

                st.markdown("---")
                st.markdown(f"### 📈 Analyse Détaillée — {selected_region} / {selected_city}")
                st.caption(f"Les graphiques ci-dessus reflètent les {filtered_points:,} points filtrés dans cette sélection.")
                
                # Charts Row 1
                c1, c2 = st.columns([2, 1])
                with c1:
                    with st.container(border=True):
                        st.subheader("📊 Distribution par Catégorie")
                        if 'Catégorie' in filtered_df.columns:
                            counts = filtered_df['Catégorie'].value_counts().head(10).reset_index()
                            counts.columns = ['Catégorie', 'Nombre']
                            fig_bar = px.bar(
                                counts,
                                x='Catégorie', y='Nombre',
                                labels={'Catégorie': 'Catégorie', 'Nombre': 'Nombre'},
                                color='Nombre',
                                color_continuous_scale='Blues',
                                text='Nombre'
                            )
                            fig_bar.update_traces(textposition='outside')
                            fig_bar.update_layout(
                                xaxis_title="", 
                                yaxis_title="Points de vente", 
                                showlegend=False, 
                                margin=dict(t=10, l=0, r=0, b=0),
                                plot_bgcolor='rgba(0,0,0,0)',
                                paper_bgcolor='rgba(0,0,0,0)',
                                font=dict(family="Space Grotesk", size=12),
                                xaxis={'categoryorder':'total descending'}
                            )
                            st.plotly_chart(fig_bar, use_container_width=True)
                        else:
                            st.info("Colonne 'Catégorie' manquante")
                
                with c2:
                    with st.container(border=True):
                        st.subheader("🎯 Formel vs Informel")
                        if 'Statut' in filtered_df.columns:
                            statut_counts = filtered_df['Statut'].value_counts()
                            fig_pie = px.pie(
                                values=statut_counts.values,
                                names=statut_counts.index,
                                color=statut_counts.index,
                                color_discrete_map={'Formel':'#10b981', 'Informel':'#ef4444'},
                                hole=0.65
                            )
                            fig_pie.update_traces(
                                textposition='inside',
                                textinfo='percent+label',
                                textfont_size=14
                            )
                            fig_pie.update_layout(
                                showlegend=False,
                                margin=dict(t=10, l=0, r=0, b=0),
                                plot_bgcolor='rgba(0,0,0,0)',
                                paper_bgcolor='rgba(0,0,0,0)',
                                font=dict(family="Space Grotesk")
                            )
                            st.plotly_chart(fig_pie, use_container_width=True)
                            
                            # Stats textuelles
                            st.markdown(f"**Formel:** {statut_counts.get('Formel', 0):,} ({pct:.1f}%)")
                            st.markdown(f"**Informel:** {statut_counts.get('Informel', 0):,} ({100-pct:.1f}%)")
                        else:
                            st.info("Colonne 'Statut' manquante")
                
                # Charts Row 2
                st.markdown("---")
                c3, c4 = st.columns(2)
                
                with c3:
                    with st.container(border=True):
                        st.subheader("🗺️ Top 10 Zones")
                        if 'Zone' in filtered_df.columns:
                            zone_counts = filtered_df['Zone'].value_counts().head(10).reset_index()
                            zone_counts.columns = ['Zone', 'Nombre']
                            fig_zones = px.bar(
                                zone_counts,
                                y='Zone', x='Nombre',
                                orientation='h',
                                color='Nombre',
                                color_continuous_scale='Viridis',
                                text='Nombre'
                            )
                            fig_zones.update_traces(textposition='outside')
                            fig_zones.update_layout(
                                xaxis_title="Nombre de points",
                                yaxis_title="",
                                showlegend=False,
                                margin=dict(t=10, l=0, r=0, b=0),
                                plot_bgcolor='rgba(0,0,0,0)',
                                paper_bgcolor='rgba(0,0,0,0)',
                                font=dict(family="Space Grotesk"),
                                yaxis={'categoryorder':'total ascending'},
                                height=400
                            )
                            st.plotly_chart(fig_zones, use_container_width=True)
                        else:
                            st.info("Colonne 'Zone' manquante")
                
                with c4:
                    with st.container(border=True):
                        st.subheader("📋 Statistiques Détaillées")
                        
                        # Densité
                        if 'Zone' in filtered_df.columns and filtered_df['Zone'].nunique() > 0:
                            avg_per_zone = len(filtered_df) / filtered_df['Zone'].nunique()
                            st.metric("Densité moyenne", f"{avg_per_zone:.1f} points/zone")
                        
                        # Top catégorie
                        if 'Catégorie' in filtered_df.columns:
                            top_cat = filtered_df['Catégorie'].value_counts().index[0]
                            top_cat_count = filtered_df['Catégorie'].value_counts().values[0]
                            st.metric("Top Catégorie", top_cat, f"{top_cat_count} points")
                        
                        # Complétude des données
                        if len(filtered_df) > 0:
                            completeness = (1 - filtered_df.isnull().sum().sum() / (len(filtered_df) * len(filtered_df.columns))) * 100
                            st.metric("Complétude des données", f"{completeness:.1f}%")
                        
                        st.markdown("---")
                        
                        # Tableau récapitulatif
                        st.markdown("**📊 Résumé par Statut et Catégorie**")
                        if 'Statut' in filtered_df.columns and 'Catégorie' in filtered_df.columns:
                            pivot = pd.crosstab(
                                filtered_df['Catégorie'],
                                filtered_df['Statut'],
                                margins=True,
                                margins_name="Total"
                            ).head(8)
                            st.dataframe(pivot, use_container_width=True)

        elif menu == "Explorateur de Données":
            st.title("🗃️ Explorateur de Données")
            st.markdown(f"Base de données complète de **{city}**")

            if filtered_df.empty:
                st.warning("🔍 Aucune donnée disponible. Lancez un scraping dans '🧪 Labo - Scraping'")
            else:
                # Barre de recherche et filtres avancés
                col_search, col_export = st.columns([3, 1])
                
                with col_search:
                    search_term = st.text_input(
                        "🔍 Rechercher",
                        placeholder="Nom du commerce, adresse, catégorie...",
                        label_visibility="collapsed"
                    )
                
                with col_export:
                    st.download_button(
                        label="📥 Exporter CSV",
                        data=filtered_df.to_csv(index=False, encoding='utf-8-sig').encode('utf-8-sig'),
                        file_name=f"export_{city}_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.csv",
                        mime="text/csv",
                        use_container_width=True
                    )
                
                # Filtrage par recherche
                if search_term:
                    mask = filtered_df.apply(lambda row: row.astype(str).str.contains(search_term, case=False).any(), axis=1)
                    display_df = filtered_df[mask]
                    st.info(f"🔎 {len(display_df)} résultat(s) trouvé(s) pour '{search_term}'")
                else:
                    display_df = filtered_df
                
                # Statistiques rapides avec vraies valeurs
                try:
                    from data_manager import get_global_stats
                    global_stats = get_global_stats()
                    total_global = global_stats['total_points']
                except:
                    total_global = len(df)
                
                col_stat1, col_stat2, col_stat3, col_stat4 = st.columns(4)
                col_stat1.metric("📊 Entrées affichées", f"{len(display_df):,}")
                col_stat2.metric("📂 Zone sélectionnée", f"{len(filtered_df):,}")
                col_stat3.metric("🌍 Total global", f"{total_global:,}")
                coverage = (len(filtered_df) / total_global * 100) if total_global > 0 else 0
                col_stat4.metric("🎯 Couverture", f"{coverage:.1f}%")

                
                st.markdown("---")
                
                # Configuration des colonnes pour un affichage optimal
                column_config = {
                    "Nom": st.column_config.TextColumn("🏪 Nom Commercial", width="large"),
                    "Catégorie": st.column_config.TextColumn("📦 Catégorie", width="medium"),
                    "Statut": st.column_config.TextColumn("⚖️ Statut", width="small"),
                    "Zone": st.column_config.TextColumn("📍 Zone", width="medium"),
                    "Latitude": st.column_config.NumberColumn("📐 Lat", format="%.5f"),
                    "Longitude": st.column_config.NumberColumn("📐 Lon", format="%.5f"),
                }
                
                # Ajouter les colonnes si elles existent
                if "Adresse" in display_df.columns:
                    column_config["Adresse"] = st.column_config.TextColumn("🏠 Adresse", width="large")
                if "Source" in display_df.columns:
                    column_config["Source"] = st.column_config.TextColumn("🔗 Source", width="small")
                if "Image" in display_df.columns:
                    column_config["Image"] = st.column_config.ImageColumn("🖼️ Image", width="small")
                
                # Table interactive
                st.dataframe(
                    display_df,
                    use_container_width=True,
                    column_config=column_config,
                    height=600,
                    hide_index=True
                )
                
                # Détails sélectionnés (optionnel - si on veut permettre la sélection)
                with st.expander("ℹ️ Informations complémentaires"):
                    st.markdown(f"""
                    **📊 Résumé des données :**
                    - Total des entrées : **{len(df):,}**
                    - Entrées filtrées : **{len(filtered_df):,}**
                    - Entrées affichées : **{len(display_df):,}**
                    - Colonnes disponibles : **{len(display_df.columns)}**
                    - Complétude : **{(1 - display_df.isnull().sum().sum() / (len(display_df) * len(display_df.columns)) if len(display_df) > 0 else 0) * 100:.1f}%**
                    """)
                    
                    if st.checkbox("Afficher les statistiques détaillées"):
                        st.write("**📈 Statistiques par colonne :**")
                        st.write(display_df.describe(include='all'))

        elif menu == "Carte Interactive":
            st.title("🗺️ Carte Interactive")
            st.markdown(f"Visualisation géographique des points de vente de **{city}**")
            
            if filtered_df.empty:
                st.warning("🔍 Aucune donnée disponible pour afficher la carte.")
            else:
                # Filtres de la carte
                col_map1, col_map2 = st.columns(2)
                
                with col_map1:
                    show_clusters = st.checkbox("🔵 Activer le clustering", value=True, help="Regrouper les points proches")
                
                with col_map2:
                    color_by = st.selectbox(
                        "🎨 Coloration",
                        options=["Catégorie", "Statut", "Zone", "Uniforme"],
                        index=0
                    )
                
                # Préparer les données pour la carte
                map_df = filtered_df.copy()
                if 'Latitude' in map_df.columns and 'Longitude' in map_df.columns:
                    map_df = map_df.dropna(subset=['Latitude', 'Longitude'])
                
                if map_df.empty:
                    st.error("❌ Aucune coordonnée GPS valide dans les données filtrées")
                else:
                    # Créer une carte Plotly avec clustering visuel
                    # Assigner des couleurs selon la sélection
                    if color_by == "Uniforme":
                        map_df['color_group'] = "Point de vente"
                        color_discrete_map = {"Point de vente": "#3b82f6"}
                    elif color_by in map_df.columns:
                        map_df['color_group'] = map_df[color_by].fillna("Non spécifié")
                        color_discrete_map = None
                    else:
                        map_df['color_group'] = "Point de vente"
                        color_discrete_map = {"Point de vente": "#3b82f6"}
                    
                    # Créer le texte de hover personnalisé
                    if 'Nom' in map_df.columns:
                        map_df['hover_text'] = map_df.apply(
                            lambda row: f"<b>{row.get('Nom', 'N/A')}</b><br>" +
                                       f"📦 {row.get('Catégorie', 'N/A')}<br>" +
                                       f"📍 {row.get('Zone', 'N/A')}<br>" +
                                       f"⚖️ {row.get('Statut', 'N/A')}",
                            axis=1
                        )
                    else:
                        map_df['hover_text'] = "Point de vente"
                    
                    # Créer la carte scatter
                    fig = px.scatter_mapbox(
                        map_df,
                        lat="Latitude",
                        lon="Longitude",
                        color="color_group",
                        color_discrete_map=color_discrete_map,
                        hover_name="hover_text" if 'hover_text' in map_df.columns else None,
                        zoom=11,
                        height=700,
                        title=f"Carte des {len(map_df)} points de vente"
                    )
                    
                    # Configurer le style de la carte
                    fig.update_layout(
                        mapbox_style="open-street-map",
                        margin={"r": 0, "t": 40, "l": 0, "b": 0},
                        legend=dict(
                            orientation="v",
                            yanchor="top",
                            y=0.99,
                            xanchor="right",
                            x=0.99,
                            bgcolor="rgba(255, 255, 255, 0.8)"
                        )
                    )
                    
                    # Ajuster les marqueurs
                    fig.update_traces(
                        marker=dict(size=8, opacity=0.7),
                        hovertemplate='%{hovertext}<extra></extra>'
                    )
                    
                    # Afficher la carte
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Statistiques de la carte
                    col_map_stat1, col_map_stat2, col_map_stat3 = st.columns(3)
                    col_map_stat1.metric("📍 Points affichés", f"{len(map_df):,}")
                    
                    if 'Zone' in map_df.columns:
                        col_map_stat2.metric("🗺️ Zones couvertes", map_df['Zone'].nunique())
                    
                    # Calculer la densité (points/km²)
                    if len(map_df) > 1:
                        from math import radians, cos, sin, asin, sqrt
                        lat_range = map_df['Latitude'].max() - map_df['Latitude'].min()
                        lon_range = map_df['Longitude'].max() - map_df['Longitude'].min()
                        
                        # Approximation de la surface en km² (1° ≈ 111 km en latitude)
                        approx_area = lat_range * lon_range * 111 * 111 * cos(radians(map_df['Latitude'].mean()))
                        if approx_area > 0:
                            density = len(map_df) / approx_area
                            col_map_stat3.metric("🔥 Densité", f"{density:.1f} pts/km²")
                    
                    # Légende interactive
                    with st.expander("📖 Légende et filtres avancés"):
                        st.markdown(f"""
                        **🎨 Code couleur actuel :** {color_by}
                        
                        **🔵 Clustering :** {'Activé' if show_clusters else 'Désactivé'}
                        
                        **📊 Conseils d'utilisation :**
                        - Zoom : Molette de la souris ou pincement tactile
                        - Déplacement : Cliquer-glisser sur la carte
                        - Hover : Survoler un point pour voir les détails
                        - Plein écran : Icône dans le coin supérieur droit
                        """)
                        
                        if color_by != "Uniforme" and color_by in map_df.columns:
                            st.write(f"**Répartition par {color_by} :**")
                            distribution = map_df[color_by].value_counts()
                            st.bar_chart(distribution)
        
        elif menu == "💬 Assistant IA":
            from groq import Groq
            
            st.title("💬 Assistant DataSight")
            st.markdown("Posez vos questions sur les données en langage naturel. Propulsé par **LLaMA 3.3 70B** via Groq.")
            
            # Vérifier si la clé API est configurée
            if "GROQ_API_KEY" not in st.secrets:
                st.error("🔑 Clé API Groq manquante! Configurez `GROQ_API_KEY` dans les secrets Streamlit.")
                st.info("""
                **Pour configurer:**
                1. Allez dans Settings → Secrets sur Streamlit Cloud
                2. Ajoutez: `GROQ_API_KEY = "votre_clé_ici"`
                3. Obtenez votre clé sur: https://console.groq.com
                """)
            else:
                # Initialiser le client Groq
                client = Groq(api_key=st.secrets["GROQ_API_KEY"])
                
                # Initialiser l'historique de conversation
                if "chat_messages" not in st.session_state:
                    st.session_state.chat_messages = []
                
                # Préparer le contexte avec les données actuelles (mis en cache simple)
                try:
                    stats_key = (
                        len(df),
                        df['Zone'].nunique() if 'Zone' in df.columns else 0,
                        df['Catégorie'].nunique() if 'Catégorie' in df.columns else 0,
                        df['Statut'].nunique() if 'Statut' in df.columns else 0,
                    )
                    cache_ok = (
                        'stats_context_key' in st.session_state
                        and st.session_state.get('stats_context_key') == stats_key
                        and 'stats_context' in st.session_state
                    )

                    if cache_ok:
                        stats_context = st.session_state['stats_context']
                    else:
                        zone_counts = df['Zone'].value_counts() if 'Zone' in df.columns else pd.Series(dtype=int)
                        cat_counts = df['Catégorie'].value_counts() if 'Catégorie' in df.columns else pd.Series(dtype=int)

                        stats_context = {
                            "total_points": len(df),
                            "zones": zone_counts.nunique() if not zone_counts.empty else 0,
                            "zones_list": zone_counts.index.tolist() if not zone_counts.empty else [],
                            "zones_top": zone_counts.head(10).to_dict() if not zone_counts.empty else {},
                            "categories": cat_counts.head(10).to_dict() if not cat_counts.empty else {},
                            "taux_formel": f"{(len(df[df['Statut']=='Formel'])/len(df)*100):.1f}%" if 'Statut' in df.columns and len(df) > 0 else "N/A",
                            "top_zone": zone_counts.index[0] if not zone_counts.empty else "N/A"
                        }
                        st.session_state['stats_context'] = stats_context
                        st.session_state['stats_context_key'] = stats_key

                    context_text = f"""
DONNÉES DATASIGHT DISPONIBLES:
- Total de points de vente: {stats_context['total_points']:,}
- Nombre de zones: {stats_context['zones']}
- Zones (Top): {stats_context['zones_top']}
- Top catégories: {stats_context['categories']}
- Taux de formalité: {stats_context['taux_formel']}
- Zone la plus dense: {stats_context['top_zone']}

Tu dois répondre UNIQUEMENT en te basant sur ces données. Si une donnée n'est pas disponible, dis-le clairement.
"""
                except Exception as e:
                    context_text = "Données non disponibles. Lancez un scraping d'abord."
                
                # Boutons d'action
                col_clear, col_info = st.columns([1, 3])
                with col_clear:
                    if st.button("🗑️ Effacer l'historique"):
                        st.session_state.chat_messages = []
                        st.rerun()
                
                with col_info:
                    st.caption(f"📊 {stats_context.get('total_points', 0):,} points • {stats_context.get('zones', 0)} zones • LLaMA 3.3 70B")
                
                st.markdown("---")
                
                # Fonctions utilitaires pour répondre localement
                def try_local_answer(prompt_text: str):
                    if df.empty:
                        return None
                    p = prompt_text.lower()
                    zones_list = stats_context.get('zones_list', [])
                    zones_top = stats_context.get('zones_top', {})
                    cats_top = stats_context.get('categories', {})
                    # Compter points par zone si la zone est mentionnée
                    if 'zone' in df.columns and ('combien' in p or 'nombre' in p or 'count' in p) and ('point' in p or 'vente' in p):
                        matched_zone = next((z for z in zones_list if z and z.lower() in p), None)
                        if matched_zone:
                            count_z = zones_top.get(matched_zone, int((df['Zone'] == matched_zone).sum()))
                            return f"📍 {matched_zone}: **{count_z:,}** points de vente." if count_z else f"📍 {matched_zone}: aucune donnée."
                        return "Je ne trouve pas cette zone dans les données. Vérifie l'orthographe ou lance un scraping."
                    # Comparaison entre deux zones mentionnées
                    if 'zone' in df.columns and ('compare' in p or ' vs ' in p or 'versus' in p):
                        mentioned = [z for z in zones_list if z and z.lower() in p]
                        if len(mentioned) >= 2:
                            z1, z2 = mentioned[0], mentioned[1]
                            c1 = zones_top.get(z1, int((df['Zone'] == z1).sum()))
                            c2 = zones_top.get(z2, int((df['Zone'] == z2).sum()))
                            leader = z1 if c1 >= c2 else z2
                            diff = abs(c1 - c2)
                            return f"🤝 Comparatif {z1} vs {z2} → {leader} en tête (+{diff} points). {z1}: {c1:,} • {z2}: {c2:,}."
                    # Taux de formalité par zone
                    if 'zone' in df.columns and ('taux' in p and 'form' in p):
                        matched_zone = next((z for z in zones_list if z and z.lower() in p), None)
                        if matched_zone:
                            zone_df = df[df['Zone'] == matched_zone]
                            if not zone_df.empty and 'Statut' in zone_df.columns:
                                formels = len(zone_df[zone_df['Statut'] == 'Formel'])
                                taux = (formels / len(zone_df) * 100) if len(zone_df) else 0
                                return f"⚖️ Taux de formalité pour {matched_zone}: {taux:.1f}% ({formels}/{len(zone_df)})."
                        return "Je ne trouve pas cette zone pour calculer le taux de formalité."
                    # Top catégories par zone
                    if 'zone' in df.columns and 'cat' in p:
                        matched_zone = next((z for z in zones_list if z and z.lower() in p), None)
                        if matched_zone:
                            zone_df = df[df['Zone'] == matched_zone]
                            if 'Catégorie' in zone_df.columns and not zone_df.empty:
                                top_cats_zone = zone_df['Catégorie'].value_counts().head(3)
                                items = ", ".join([f"{k}: {v:,}" for k, v in top_cats_zone.items()])
                                return f"🏷️ Top catégories à {matched_zone}: {items}"
                        # pas de zone explicite -> continuer
                    # Top 3 zones
                    if ('top 3 zones' in p or 'top trois zones' in p or 'top zones' in p) and zones_top:
                        top_items = list(zones_top.items())[:3]
                        formatted = ", ".join([f"{z}: {c:,}" for z, c in top_items])
                        return f"🏆 Top zones: {formatted}"
                    # Zone la plus dense / top zone
                    if ('zone la plus dense' in p or 'plus dense' in p or 'top zone' in p) and stats_context.get('top_zone'):
                        topz = stats_context.get('top_zone')
                        count_topz = stats_context.get('zones_top', {}).get(topz, 0)
                        return f"🔥 Zone la plus dense: **{topz}** avec **{count_topz:,}** points."
                    # Top catégories
                    if ('top catégories' in p or 'top categorie' in p or 'catégories' in p) and stats_context.get('categories'):
                        items = [f"{k}: {v:,}" for k, v in cats_top.items()]
                        return "🏷️ Top catégories: " + ", ".join(items)
                    # Combien de catégories / zones (globaux)
                    if 'combien' in p or 'nombre' in p:
                        if 'catégor' in p and cats_top:
                            return f"📦 Nombre de catégories distinctes: {len(cats_top)} (top: {', '.join(list(cats_top.keys())[:3])})"
                        if 'zone' in p and zones_list:
                            return f"🗺️ Nombre de zones couvertes: {len(zones_list)}"
                    # Taux de formalité
                    if 'taux de formalité' in p or 'formal' in p:
                        return f"⚖️ Taux de formalité: {stats_context.get('taux_formel', 'N/A')}"
                    return None

                # Afficher l'historique des messages
                for message in st.session_state.chat_messages:
                    with st.chat_message(message["role"]):
                        st.markdown(message["content"])

                # Variable pour stocker le prompt (de l'input ou d'un bouton)
                prompt = None

                # Input utilisateur
                if user_input := st.chat_input("Ex: Combien de points de vente à Casablanca?"):
                    prompt = user_input
                # Suggestions de questions
                if len(st.session_state.chat_messages) == 0:
                    st.markdown("### 💡 Questions suggestions")
                    top_zone = stats_context.get('top_zone', 'cette zone')
                    top_zones_keys = list(stats_context.get('zones_top', {}).keys())
                    default_compare = "Compare Rabat et Marrakech"
                    if len(top_zones_keys) >= 2:
                        default_compare = f"Compare {top_zones_keys[0]} et {top_zones_keys[1]}"

                    top_cat_keys = list(stats_context.get('categories', {}).keys())
                    top_cat = top_cat_keys[0] if top_cat_keys else "les top catégories"

                    suggestions = [
                        f"Combien de points de vente à {top_zone}?" if top_zone != "N/A" else "Combien de points de vente dans une zone donnée?",
                        "Quelles sont les top 3 zones?",
                        default_compare,
                        "Quel est le taux de formalité moyen?",
                        f"Quelles sont les top catégories?" if top_cat_keys else "Quelles sont les catégories principales?"
                    ]
                    
                    cols = st.columns(2)
                    for idx, suggestion in enumerate(suggestions):
                        with cols[idx % 2]:
                            if st.button(f"💬 {suggestion}", key=f"sug_{idx}", use_container_width=True):
                                prompt = suggestion
                
                # Traiter le prompt (de l'input ou des suggestions)
                if prompt:
                    # Ajouter le message utilisateur
                    st.session_state.chat_messages.append({"role": "user", "content": prompt})
                    
                    with st.chat_message("user"):
                        st.markdown(prompt)

                    # Tentative de réponse locale (basée sur df)
                    local_answer = try_local_answer(prompt)
                    if local_answer:
                        local_answer = f"🧮 Réponse locale\n{local_answer}"
                        with st.chat_message("assistant"):
                            st.markdown(local_answer)
                        st.session_state.chat_messages.append({"role": "assistant", "content": local_answer})
                        st.rerun()
                    
                    # Préparer les messages pour Groq
                    messages = [
                        {
                            "role": "system",
                            "content": f"""Tu es un assistant IA spécialisé dans l'analyse de données pour DataSight, une plateforme d'analyse de points de vente au Maroc.

{context_text}

Réponds de manière claire, précise et professionnelle. Utilise des émojis pour rendre les réponses plus engageantes. Si on te demande des analyses, fournis des insights pertinents."""
                        }
                    ]
                    
                    # Ajouter les derniers messages (limiter à 10 pour le contexte)
                    messages.extend(st.session_state.chat_messages[-10:])
                    
                    # Appeler Groq avec streaming
                    with st.chat_message("assistant"):
                        message_placeholder = st.empty()
                        full_response = ""
                        
                        try:
                            with st.spinner("🤔 Réflexion..."):
                                completion = client.chat.completions.create(
                                    model="llama-3.3-70b-versatile",
                                    messages=messages,
                                    temperature=0.7,
                                    max_completion_tokens=1024,
                                    top_p=1,
                                    stream=True,
                                )
                                
                                for chunk in completion:
                                    if chunk.choices[0].delta.content:
                                        full_response += chunk.choices[0].delta.content
                                        message_placeholder.markdown(full_response + "▌")
                                
                                message_placeholder.markdown(full_response)
                            
                            # Ajouter la réponse à l'historique
                            st.session_state.chat_messages.append({"role": "assistant", "content": full_response})
                            
                        except Exception as e:
                            error_msg = f"❌ Erreur lors de l'appel à Groq: {str(e)}"
                            st.error(error_msg)
                            st.session_state.chat_messages.append({"role": "assistant", "content": error_msg})
                    
                    st.rerun()
        
        elif menu == "🧪 Labo - Scraping":
            import sys
            sys.path.append('.')
            
            from scraping_orchestrator import ScrapingOrchestrator
            from data_manager import get_global_stats, get_all_zones_history
            
            st.title("🧪 Laboratoire de Scraping")
            st.markdown("Gérez le scraping des données de points de vente pour tout le Maroc.")
            
            # Onglets
            tab1, tab2, tab3 = st.tabs(["🚀 Scraping", "📊 Historique", "⚙️ Configuration"])
            
            with tab1:
                st.subheader("Lancer un scraping")
                
                # Type de scraping
                scraping_mode = st.radio(
                    "Mode de scraping",
                    ["Sélection personnalisée", "Toutes les régions", "Toutes les villes", "Tout le Maroc"],
                    horizontal=True
                )
                
                selected_zones = []
                all_city_options = sorted(set(list(CITIES.keys()) + [c for lst in REGION_CITIES.values() for c in lst]))
                
                if scraping_mode == "Sélection personnalisée":
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("**📍 Régions**")
                        selected_regions = st.multiselect(
                            "Sélectionner les régions",
                            options=list(REGIONS.keys()),
                            label_visibility="collapsed"
                        )
                        selected_zones.extend([f"Région: {r}" for r in selected_regions])
                    
                    with col2:
                        st.markdown("**🏙️ Villes**")
                        filtered_city_options = all_city_options
                        if selected_regions:
                            filtered_city_options = sorted({c for r in selected_regions for c in REGION_CITIES.get(r, [])} or all_city_options)
                        selected_cities = st.multiselect(
                            "Sélectionner les villes",
                            options=filtered_city_options,
                            label_visibility="collapsed"
                        )
                        selected_zones.extend([f"Ville: {c}" for c in selected_cities])
                
                elif scraping_mode == "Toutes les régions":
                    selected_zones = [f"Région: {r}" for r in REGIONS.keys()]
                    st.info(f"✅ {len(selected_zones)} régions sélectionnées")
                
                elif scraping_mode == "Toutes les villes":
                    selected_zones = [f"Ville: {c}" for c in all_city_options]
                    st.info(f"✅ {len(selected_zones)} villes sélectionnées")
                
                elif scraping_mode == "Tout le Maroc":
                    selected_zones = [f"Région: {r}" for r in REGIONS.keys()]
                    st.info(f"✅ Scraping complet du Maroc ({len(selected_zones)} régions)")
                
                # Paramètres avancés
                with st.expander("⚙️ Paramètres avancés"):
                    col_dup1, col_dup2 = st.columns(2)
                    
                    with col_dup1:
                        st.markdown("**🧹 Détection de doublons**")
                        detection_mode = st.radio(
                            "Mode",
                            ["⚡ Rapide (sans nettoyage)", "🎯 Standard (optimisé)", "🔍 Complet (lent)"],
                            help="""
                            ⚡ Rapide : Pas de détection de doublons (~30s/ville)
                            🎯 Standard : Grille spatiale optimisée (~1-2min/ville) [RECOMMANDÉ]
                            🔍 Complet : Comparaison exhaustive (~13min/ville)
                            """,
                            index=1  # Standard par défaut
                        )
                    
                    with col_dup2:
                        st.markdown("**🔧 Stratégie de fusion**")
                        duplicate_strategy = st.selectbox(
                            "Stratégie de fusion",
                            ["keep_best", "keep_first", "keep_osm", "keep_atp"],
                            help="""
                            • keep_best: Garde l'entrée la plus complète
                            • keep_first: Garde la première occurrence
                            • keep_osm: Priorité aux données OSM
                            • keep_atp: Priorité aux données ATP
                            """,
                            label_visibility="visible"
                        )
                        st.caption("""\
                        • keep_best : privilégie la fiche la plus riche (téléphone, horaires, adresse)
                        • keep_first : conserve la première entrée rencontrée (ne modifie pas l'historique)
                        • keep_osm : si conflit, on garde la version OpenStreetMap
                        • keep_atp : si conflit, on garde la version ATP (sites officiels enseignes)
                        """)
                    
                    # Affichage des estimations
                    st.markdown("---")
                    estimated_time = {
                        "⚡ Rapide (sans nettoyage)": 0.5,
                        "🎯 Standard (optimisé)": 1.5,
                        "🔍 Complet (lent)": 13
                    }[detection_mode]
                    
                    total_estimated = estimated_time * len(selected_zones)
                    
                    col_est1, col_est2 = st.columns(2)
                    col_est1.metric("⏱️ Temps estimé/zone", f"{estimated_time:.1f} min")
                    col_est2.metric("⏱️ Temps total estimé", f"{total_estimated:.1f} min")
                    
                    show_logs = st.checkbox("Afficher les logs détaillés", value=True)
                
                # Bouton de lancement
                st.markdown("---")
                col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 2])
                
                with col_btn1:
                    start_scraping = st.button("🚀 Lancer le scraping", type="primary", use_container_width=True, disabled=len(selected_zones) == 0)
                
                with col_btn2:
                    if st.button("🔄 Rafraîchir", use_container_width=True):
                        st.rerun()
                
                # Zone de scraping
                if start_scraping and selected_zones:
                    st.markdown("---")
                    
                    # Utiliser st.status pour les mises à jour en temps réel
                    with st.status(f"🔄 Scraping de {len(selected_zones)} zone(s)...", expanded=True) as status:
                        # Métriques en temps réel
                        metrics_container = st.empty()
                        
                        # État de progression
                        progress_state = {
                            'current': 0,
                            'total': len(selected_zones),
                            'points': 0,
                            'zones_done': []
                        }
                        
                        def update_metrics():
                            with metrics_container.container():
                                col1, col2, col3 = st.columns(3)
                                col1.metric("🎯 Zones", f"{progress_state['current']}/{progress_state['total']}")
                                col2.metric("📊 Points", progress_state['points'])
                                col3.metric("✅ Terminées", len(progress_state['zones_done']))
                        
                        # Callbacks
                        def progress_callback(current, total, message):
                            progress_state['current'] = current
                            progress_state['total'] = total
                            st.write(f"⏳ **{current}/{total}** - {message}")
                            update_metrics()
                        
                        def log_callback(message, level):
                            if level in ['INFO', 'SUCCESS']:
                                if 'points collectés' in message.lower():
                                    try:
                                        points = int(message.split()[0])
                                        progress_state['points'] += points
                                        update_metrics()
                                    except:
                                        pass
                                st.write(f"💬 {message}")
                        
                        # Orchestrateur
                        orchestrator = ScrapingOrchestrator(verbose=True)
                        orchestrator.set_progress_callback(progress_callback)
                        orchestrator.set_log_callback(log_callback)
                        
                        # Déterminer le mode de scraping
                        skip_duplicates = (detection_mode == "⚡ Rapide (sans nettoyage)")
                        use_spatial_optimization = (detection_mode == "🎯 Standard (optimisé)")
                        
                        if skip_duplicates:
                            st.write("⚡ **Mode rapide activé** - Pas de détection de doublons")
                        elif use_spatial_optimization:
                            st.write("🎯 **Mode optimisé activé** - Grille spatiale (7x plus rapide)")
                        else:
                            st.write("🔍 **Mode complet activé** - Comparaison exhaustive")
                        
                        # Lancer le scraping
                        import time
                        start_time = time.time()
                        
                        st.write("🚀 **Démarrage du scraping...**")
                        update_metrics()
                        
                        summary = orchestrator.scrape_multiple_zones(
                            selected_zones, 
                            duplicate_strategy,
                            skip_duplicates=skip_duplicates
                        )
                        
                        elapsed_time = time.time() - start_time
                        
                        # Mise à jour finale
                        status.update(label=f"✅ Scraping terminé en {elapsed_time:.1f}s!", state="complete")
                    
                    
                    # Résultats finaux
                    st.markdown("---")
                    st.subheader("📊 Résultats du scraping")
                    
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("✅ Zones réussies", summary['success_count'])
                    with col2:
                        st.metric("📊 Points collectés", summary['total_points'])
                    with col3:
                        st.metric("❌ Erreurs", summary['error_count'])
                    with col4:
                        st.metric("⏱️ Durée", f"{elapsed_time:.1f}s")
                    
                    # Tableau des résultats
                    if summary['results']:
                        st.markdown("### 📊 Détails par zone")
                        results_df = orchestrator.get_results_dataframe()
                        st.dataframe(results_df, use_container_width=True)
                    
                    # Erreurs
                    if summary['errors']:
                        st.markdown("### ⚠️ Erreurs rencontrées")
                        for error in summary['errors']:
                            st.error(f"**{error['zone']}**: {error['error']}")
            
            with tab2:
                st.subheader("📜 Historique des scrapings")
                
                try:
                    # Statistiques globales
                    global_stats = get_global_stats()
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Zones scrapées", global_stats['total_zones'])
                    with col2:
                        st.metric("Points totaux", global_stats['total_points'])
                    with col3:
                        st.metric("Mises à jour", global_stats['total_updates'])
                    
                    st.markdown("---")
                    
                    # Historique détaillé
                    all_histories = get_all_zones_history()
                    
                    if all_histories:
                        st.markdown("### 📋 Historique par zone")
                        
                        for history in all_histories:
                            with st.expander(f"🗺️ {history['zone']} ({len(history['updates'])} mises à jour)"):
                                st.json(history)
                    else:
                        st.info("Aucun historique disponible. Lancez un scraping pour commencer.")
                
                except Exception as e:
                    st.error(f"Erreur lors du chargement de l'historique: {e}")
            
            with tab3:
                st.subheader("⚙️ Configuration")
                
                st.markdown("### 📍 Zones disponibles")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**Régions administratives**")
                    st.info(f"{len(REGIONS)} régions configurées")
                    for region_name in REGIONS.keys():
                        st.text(f"• {region_name}")
                
                with col2:
                    st.markdown("**Grandes villes**")
                    st.info(f"{len(CITIES)} villes configurées")
                    for city_name in list(CITIES.keys())[:15]:  # Afficher les 15 premières
                        st.text(f"• {city_name}")
                    if len(CITIES) > 15:
                        st.text(f"... et {len(CITIES) - 15} autres")
                
                st.markdown("---")
                st.markdown("### 🔧 Paramètres de scraping")
                
                st.json(SCRAPING_CONFIG)
                
                st.markdown("---")
                st.markdown("### 📂 Structure des fichiers")
                st.code("""
data/          # Fichiers CSV des points de vente
logs/          # Logs de scraping
backups/       # Backups automatiques
history/       # Historique JSON des mises à jour
                """)
               
    elif st.session_state["authentication_status"] is False:
        st.error('Username/password incorrect')
    elif st.session_state["authentication_status"] is None:
        st.warning('Veuillez vous connecter pour accéder à la plateforme.')

if __name__ == "__main__":
    main()

