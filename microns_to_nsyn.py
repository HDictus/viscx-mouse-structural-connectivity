import pandas as pd
inh_synapses = pd.read_csv("inhibitory_synapses_onto_column.csv")
import matplotlib.pyplot as plt
synconn = inh_synapses.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].sum()
cell_types = pd.read_csv("cell_types.csv")
inh_synapses['pre_type'] = cell_types.set_index('cell_id').loc[inh_synapses['pre_soma_id'], 'm_type'].values
# exclude one cell not in cell_types
inh_synapses = inh_synapses[~(inh_synapses['post_soma_id'] == 347177)]
inh_synapses['post_type'] = cell_types.set_index('cell_id').loc[inh_synapses['post_soma_id'], 'm_type'].values

import numpy as np

data = []
for (pre, post), syns in inh_synapses.groupby(['pre_type', 'post_type']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max(), density=True, alpha=0.2)
    sample = list(nsyn_conn)
    from_ = pre
    to_ = post
    mean = np.mean(sample)
    std = np.std(sample)
    size = len(sample)
    data.append({'from': from_, 'to': to_, 'mean': mean, 'std': std, 'size': size, 'sample': ','.join([str(s) for s in sample])})

synapses_per_connecion = pd.DataFrame(data)
synapses_per_connecion.to_csv("nsyn_per_connection.tsv", sep='\t')

boundaries = pd.read_csv("schneider-mizell-layer-boundaries.csv", header=None)

def pick_layer(position):
    """Based on fig. 3"""
    layer = 1
    for b in boundaries[1]:
        if position < b:
            return f"L{layer}"
        layer += 1

cell_types['layer'] = [pick_layer(pos) for pos in cell_types['pt_position_um_y']]



inh_synapses['pre_layer'] = cell_types.set_index('cell_id').loc[inh_synapses['pre_soma_id'], 'layer'].values
inh_synapses['post_layer'] = cell_types.set_index('cell_id').loc[inh_synapses['post_soma_id'], 'layer'].values

data = []
for (pre, prel, post, pol), syns in inh_synapses.groupby(['pre_type', 'pre_layer', 'post_type', 'post_layer']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max(), density=True, alpha=0.2)
    sample = list(nsyn_conn)
    from_ = f'{prel}_{pre}'
    to_ = f'{pol}_{post}'
    mean = np.mean(sample)
    std = np.std(sample)
    size = len(sample)
    data.append({'from': from_, 'to': to_, 'mean': mean, 'std': std, 'size': size, 'sample': ','.join([str(s) for s in sample])})

synapses_per_connecion = pd.DataFrame(data)

synapses_per_connecion.to_csv("nsyn_per_connection_layered.tsv", sep='\t')

inh_synapses['postl_ltype'] = [typ[:2] if typ.startswith('L') else None for typ in inh_synapses['post_type']]

print("Visualizing nsyn distribution to different excitatory mtypes from each inhibitory type")
print("see nsyn_distrs")
from pathlib import Path
Path("nsyn_distrs").mkdir(exist_ok=True)
for (pret, prel), syns in inh_synapses.groupby(['pre_type', 'pre_layer']):
    for pol, lsyns in syns.groupby('postl_ltype'):
        fig = plt.figure()
        for postyp, pathway in lsyns.groupby('post_type'):
            if postyp.startswith("L"):
                nsyn = pathway.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
                plt.hist(nsyn, label=postyp, alpha=0.2, bins=nsyn.max(), density=True)
        plt.legend()
        plt.savefig(f"nsyn_distrs/{prel}_{pret}-{pol}_EXC.png")
        plt.close()


data = []
for (pre, prel, post, pol), syns in inh_synapses.groupby(['pre_type', 'pre_layer', 'post_type', 'post_layer']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max(), density=True, alpha=0.2)
    sample = list(nsyn_conn)
    from_ = f'{prel}_{pre}'
    to_ = f'{pol}_{post}'
    if post.startswith("L"):
        to_ = f'{post[:2]}_PC'
    mean = np.mean(sample)
    std = np.std(sample)
    size = len(sample)
    data.append({'from': from_, 'to': to_, 'mean': mean, 'std': std, 'size': size, 'sample': ','.join([str(s) for s in sample])})


synapses_per_connecion = pd.DataFrame(data)
synapses_per_connecion.to_csv("nsyn_per_connection_by_conntype.tsv", sep='\t')

syn_per_conn_cre = synapses_per_connecion.copy()

def cre_line(typ):
    typ = typ.replace("DTC", "SST").replace("ITC", "VIP").replace("PTC", "PV").replace("STC", "REST")
    return typ

syn_per_conn_cre['to'] = [cre_line(t) for t in syn_per_conn_cre['to']]

syn_per_conn_cre['from'] = [cre_line(t) for t in syn_per_conn_cre['from']]

syn_per_conn_cre.to_csv("nsyn_per_connection_by_cre.tsv", sep="\t")


inh_synapses.loc[[s is not None for s in inh_synapses['postl_ltype']], 'post_layer'] = [s for s in inh_synapses['postl_ltype'] if s is not None]

data = []
for (pre, prel, post, pol), syns in inh_synapses.groupby(['pre_type', 'pre_layer', 'post_type', 'post_layer']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max(), density=True, alpha=0.2)
    sample = list(nsyn_conn)
    from_ = f'{prel}_{pre}'
    to_ = f'{pol}_{post}'
    if post.startswith("L"):
        to_ = f'{post[:2]}_PC'
    mean = np.mean(sample)
    std = np.std(sample)
    size = len(sample)
    data.append({'from': from_, 'to': to_, 'mean': mean, 'std': std, 'size': size, 'sample': ','.join([str(s) for s in sample])})
synapses_per_connecion = pd.DataFrame(data)
synapses_per_connecion.to_csv("nsyn_per_connection_labeled_layer.tsv", sep='\t')

pways = inh_synapses.groupby(['pre_type', 'pre_layer', 'post_type', 'post_layer']).apply(lambda df: len(df.groupby(['pre_soma_id', 'post_soma_id']).count()) / (df['pre_soma_id'].nunique() * df['post_soma_id'].nunique()))
pways

import seaborn
print("Plotting connection probability")

fig, a = plt.subplots(figsize=(15, 15))
seaborn.heatmap(pways.reset_index().pivot_table(index=['pre_layer', 'pre_type'], columns=['post_layer', 'post_type']), ax=a)
plt.yticks(rotation=0)
plt.show()
pways
pways.to_csv("connection_probability_schneider-mizell.csv")

