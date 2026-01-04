import streamlit as st
import pandas as pd

st.markdown("<h1 style='text-align: center;'>Data Visualizer</h1>", unsafe_allow_html=True)
st.markdown("---", unsafe_allow_html=True)

files_names = list()
files = st.file_uploader("Uploader Multiple Files", type=["csv"], accept_multiple_files=True)

if files:
    for file in files:
        files_names.append(file.name)
    
    selected_files = st.multiselect("Select Files", options=files_names)
    
    if selected_files:
        option_list = [
            "mp", "fg", "fga", "fg%", "3p", "3pa", "3p%", "ft", "fta", "ft%", "orb", "drb",
            "trb", "ast", "stl", "blk", "tov", "pf", "pts", "+/-", "ts%", "efg%", "3par",
            "ftr", "orb%", "drb%", "trb%", "ast%", "stl%", "blk%", "tov%", "usg%", "ortg",
            "drtg", "mp_max", "fg_max", "fga_max", "fg%_max", "3p_max", "3pa_max", "3p%_max",
            "ft_max", "fta_max", "ft%_max", "orb_max", "drb_max", "trb_max", "ast_max", "stl_max",
            "blk_max", "tov_max", "pf_max", "pts_max", "+/-_max", "ts%_max", "efg%_max", "3par_max",
            "ftr_max", "orb%_max", "drb%_max", "trb%_max", "ast%_max", "stl%_max", "blk%_max", "tov%_max",
            "usg%_max", "ortg_max", "drtg_max", "team", "total", "home", "index_opp", "mp_opp", "fg_opp",
            "fga_opp", "fg%_opp", "3p_opp", "3pa_opp", "3p%_opp", "ft_opp", "fta_opp", "ft%_opp", "orb_opp",
            "drb_opp", "trb_opp", "ast_opp", "stl_opp", "blk_opp", "tov_opp", "pf_opp", "pts_opp", "+/-_opp",
            "ts%_opp", "efg%_opp", "3par_opp", "ftr_opp", "orb%_opp", "drb%_opp", "trb%_opp", "ast%_opp",
            "stl%_opp", "blk%_opp", "tov%_opp", "usg%_opp", "ortg_opp", "drtg_opp", "mp_max_opp", "fg_max_opp",
            "fga_max_opp", "fg%_max_opp", "3p_max_opp", "3pa_max_opp", "3p%_max_opp", "ft_max_opp", "fta_max_opp",
            "ft%_max_opp", "orb_max_opp", "drb_max_opp", "trb_max_opp", "ast_max_opp", "stl_max_opp", "blk_max_opp",
            "tov_max_opp", "pf_max_opp", "pts_max_opp", "+/-_max_opp", "ts%_max_opp", "efg%_max_opp", "3par_max_opp",
            "ftr_max_opp", "orb%_max_opp", "drb%_max_opp", "trb%_max_opp", "ast%_max_opp", "stl%_max_opp", "blk%_max_opp",
            "tov%_max_opp", "usg%_max_opp", "ortg_max_opp", "drtg_max_opp", "team_opp", "total_opp", "home_opp", "season", "date"
        ]
        
        option = st.radio("Select Entity Against Date", options=option_list)
        
        if option != "None":
            print(option)
            for file in files:
                if file.name in selected_files:
                    nba_games=pd.read_csv(file)
                    print(nba_games[option])

            # Code for ML prediction based on selected files and option
            # Display the result of prediction
