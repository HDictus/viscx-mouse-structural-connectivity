mkdir -p data_preparation/schneider-mizell-2023
cd data_preparation/schneider-mizell-2023
wget https://zenodo.org/records/7641781/files/cell_types.csv
wget https://zenodo.org/records/7641781/files/inhibitory_synapses_onto_column.csv
wget https://zenodo.org/records/10463756/files/inhibitory_edgelist.csv

python ../../data_scripts/create_schneider_mizell_dataframes.py