import pandas as pd
pd.read_csv("all_input_synapses.csv")
synapses = pd.read_csv("all_input_synapses.csv")
synapses.columns
inh_synapses = pd.read_csv("inhibitory_synapses_onto_column.csv")
inh_synapses
inh_synapses.columns
inh_synapses.groupby(['pre_soma_id', 'post_soma_id']).count()
inh_synapses.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].sum()
import matplotlib.pyplot as plt
plt.hist(inh_synapses.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].sum())
plt.show()
plt.hist(inh_synapses.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].sum(), bins=)
synconn = inh_synapses.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].sum()
plt.hist(inh_synapses.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].sum(), bins=synconn.max())
plt.show()
inh_synapses
inh_synapses.columns
cell_types = pd.read_csv("cell_types.csv")
cell_types
inh_synapses['pre_type'] = cell_types.set_index('cell_id').loc[inh_synapses['pre_soma_id']]
inh_synapses['pre_type'] = cell_types.set_index('cell_id').loc[inh_synapses['pre_soma_id'], 'm-type']
cell_types.columns
inh_synapses['pre_type'] = cell_types.set_index('cell_id').loc[inh_synapses['pre_soma_id'], 'm_type']
cell_types
cell_types.cell_id.value_counts()
cell_types.cell_id.value_counts().unique()
inh_synapses['pre_type'] = cell_types.set_index('cell_id').loc[inh_synapses['pre_soma_id'], 'm_type'].values
inh_synapses['post_type'] = cell_types.set_index('cell_id').loc[inh_synapses['post_soma_id'], 'm_type'].values
inh_synapses
inh_synapsees = inh_synapses[~(inh_synapses['post_cell_id'] == 347177)]
inh_synapsees = inh_synapses[~(inh_synapses['post_soma_id'] == 347177)]
inh_synapses['post_type'] = cell_types.set_index('cell_id').loc[inh_synapses['post_soma_id'], 'm_type'].values
inh_synapses
inh_synapses['post_soma_id'] == 347177)
inh_synapses['post_soma_id'] == 347177
(inh_synapses['post_soma_id'] == 347177).sum()
~(inh_synapses['post_soma_id'] == 347177).sum()
~(inh_synapses['post_soma_id'] == 347177)
inh_synapses[~(inh_synapses['post_soma_id'] == 347177)]
inh_synapses = inh_synapses[~(inh_synapses['post_soma_id'] == 347177)]
inh_synapses['post_type'] = cell_types.set_index('cell_id').loc[inh_synapses['post_soma_id'], 'm_type'].values
inh_synapses
for (pre, post), syns in inh_synapses.groupby(['pre_type', 'post_type']):
    nsyn_conn = nyns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
for (pre, post), syns in inh_synapses.groupby(['pre_type', 'post_type']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max())
plt.show()
for (pre, post), syns in inh_synapses.groupby(['pre_type', 'post_type']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max())
plt.show()
for (pre, post), syns in inh_synapses.groupby(['pre_type', 'post_type']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max(), density=True, alpha=0.2)
plt.show()
data = []
for (pre, post), syns in inh_synapses.groupby(['pre_type', 'post_type']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max(), density=True, alpha=0.2)
    sample = list[nsyn_conn]
    from_ = pre
    to_ = post
    mean = np.mean(sample)
    std = np.std(sample)
    size = len(sample)
import numpy as np
data = []
for (pre, post), syns in inh_synapses.groupby(['pre_type', 'post_type']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max(), density=True, alpha=0.2)
    sample = list[nsyn_conn]
    from_ = pre
    to_ = post
    mean = np.mean(sample)
    std = np.std(sample)
    size = len(sample)
    data.append({'from': from_, 'to': to_, 'mean': mean, 'std': std, 'size': size, 'sample': ','.join([str(s) for s in sample])})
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
synapses_per_connection
synapses_per_connecion
synapses_per_connecion.to_csv("nsyn_per_connection.csv")
synapses_per_connecion.to_csv("nsyn_per_connection.csv", sep='\t')
inh_synapses['pre_bbp_type']
def map_thing():
    no
synapses_per_connecion.to_csv("nsyn_per_connection.tsv", sep='\t')
def map_type(m_type, layer, sclass):
    if sclass == 'EXC' and layer in [2, 3, 4, 6]:
        return f'L{layer}_*PC'
    if sclass == 'EXC':
        # layer 5:
        return {
            'L5b': 'L5_UPC',
            'L5ET': 'L5_TPC:A',
            'L5NP': 'L5_TPC:A',
            'L5a': 'L5_TPC:B|L5_TPC:C'
            }
    return
cell_types.columns
cell_types.cell_type_manual
cell_types.cell_type_manual.unique()
data = []
for (pre, post), syns in inh_synapses.groupby(['pre_type', 'post_type']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    if post.startswith("L"):
        plt.hist(nsyn_conn, bins=nsyn_conn.max(), density=True, alpha=0.2)
    sample = list(nsyn_conn)
    from_ = pre
    to_ = post
    mean = np.mean(sample)
    std = np.std(sample)
    size = len(sample)
    data.append({'from': from_, 'to': to_, 'mean': mean, 'std': std, 'size': size, 'sample': ','.join([str(s) for s in sample])})
for pre, syns in inh_synapses.groupby('pre_type'):
    fig = plt.figure()
    for post, s in syns.groupby('post_type'):
        nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])
synapses_per_connection
synapses_per_connecion
for pre, pathway in synapses_per_connecsion.groupby('from'):
    pass
data = []
for (pre, layer, post), syns in inh_synapses.groupby(['pre_type', 'layer', 'post_type']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max(), density=True, alpha=0.2)
    sample = list(nsyn_conn)
    from_ = f'{layer}_{pre}'
    to_ = post
    mean = np.mean(sample)
    std = np.std(sample)
    size = len(sample)
    data.append({'from': from_, 'to': to_, 'mean': mean, 'std': std, 'size': size, 'sample': ','.join([str(s) for s in sample])})
cell_types
inh_synapses
inh_synapses.columns
cell_types['layer'] = [pick_layer(pos) for pos in cell_types['pt_position_um_y'] ]
cell_types['layer'] = [pick_layer(pos) for pos in cell_types['pt_position_um_y']]
def pick_layer(position)L
def pick_layer(position):
    """Based on fig. 3"""
    pass
boundaries = pd.read_csv("schneider-mizell-layer-boundaries.csv")
def pick_layer(position):
    """Based on fig. 3"""
    layer = 1
    for b in boundaries:
        if position < b:
            return f"L{layer}"
        layer += 1
cell_types['layer'] = [pick_layer(pos) for pos in cell_types['pt_position_um_y']]
boundaries
boundaries.columns
boundaries = pd.read_csv("schneider-mizell-layer-boundaries.csv", header=None)
boundaries
def pick_layer(position):
    """Based on fig. 3"""
    layer = 1
    for b in boundaries[1]:
        if position < b:
            return f"L{layer}"
        layer += 1
cell_types['layer'] = [pick_layer(pos) for pos in cell_types['pt_position_um_y']]
cell_types
data = []
for (pre, layer, post), syns in inh_synapses.groupby(['pre_type', 'layer', 'post_type']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max(), density=True, alpha=0.2)
    sample = list(nsyn_conn)
    from_ = f'{layer}_{pre}'
    to_ = post
    mean = np.mean(sample)
    std = np.std(sample)
    size = len(sample)
    data.append({'from': from_, 'to': to_, 'mean': mean, 'std': std, 'size': size, 'sample': ','.join([str(s) for s in sample])})
inh_synapses['pre_layer'] = cell_types.set_index('cell_id').loc[inh_synapses['pre_soma_id'], 'layer'].values
inh_synapses['post_layer'] = cell_types.set_index('cell_id').loc[inh_synapses['post_soma_id'], 'layer'].values
data = []
for (pre, layer, post), syns in inh_synapses.groupby(['pre_type', 'layer', 'post_type']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max(), density=True, alpha=0.2)
    sample = list(nsyn_conn)
    from_ = f'{layer}_{pre}'
    to_ = post
    mean = np.mean(sample)
    std = np.std(sample)
    size = len(sample)
    data.append({'from': from_, 'to': to_, 'mean': mean, 'std': std, 'size': size, 'sample': ','.join([str(s) for s in sample])})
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
data
synapses_per_connecion.to_csv("nsyn_per_connection.tsv", sep='\t')
for pre, pathway in synapses_per_connecsion.groupby('from'):
    fig = plt.figure()
    for row in pathway.iterrows():
        plt.hist(row['sample'], label=row['to'])
    plt.show()
for pre, pathway in synapses_per_connecion.groupby('from'):
    fig = plt.figure()
    for row in pathway.iterrows():
        plt.hist(row['sample'], label=row['to'])
    plt.show()
for pre, pathway in synapses_per_connecion.groupby('from'):
    fig = plt.figure()
    for _, row in pathway.iterrows():
        plt.hist(row['sample'], label=row['to'])
    plt.show()
for pre, pathway in synapses_per_connecion.groupby('from'):
    fig = plt.figure()
    for _, row in pathway.iterrows():
        plt.hist([[int(c) for c in row['sample'].split(',')]], label=row['to'])
    plt.show()
for pre, pathway in synapses_per_connecion.groupby('from'):
    fig = plt.figure()
    for _, row in pathway.iterrows():
        plt.hist([[int(c) for c in row['sample'].split(',')]], label=row['to'], alpha=0.2)
    plt.legend()
    plt.show()
for (pret, prel), syns in inh_synapses.groupby(['pre_type', 'pre_layer']):
    for pol, lsyns in syns.groupby('post_layer'):
        fig = plt.figure()
        for postyp, pathway in syns.groupby('post_type'):
            if postyp.startswith("L"):
                plt.hist(pathway.groupby(['pre_soma_id', 'post_soma_id']).count().values, label=postyp, alpha=0.2)
        plt.legend()
        plt.show()
for (pret, prel), syns in inh_synapses.groupby(['pre_type', 'pre_layer']):
    for pol, lsyns in syns.groupby('post_layer'):
        fig = plt.figure()
        for postyp, pathway in syns.groupby('post_type'):
            if postyp.startswith("L"):
                plt.hist(pathway.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].sum(), label=postyp, alpha=0.2)
        plt.legend()
        plt.show()
for (pret, prel), syns in inh_synapses.groupby(['pre_type', 'pre_layer']):
    for pol, lsyns in syns.groupby('post_layer'):
        fig = plt.figure()
        for postyp, pathway in syns.groupby('post_type'):
            if postyp.startswith("L"):
                nsyn = pathway.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
                plt.hist(nsyn, label=postyp, alpha=0.2, bins=nsyn.max())
        plt.legend()
        plt.show()
inh_synapses['postl_ltype'] = [typ[:2] if typ.startswith('L') else None for typ in inh_synapses['post_type']]
inh_synapses
inh_synapses['postl_ltype']
for (pret, prel), syns in inh_synapses.groupby(['pre_type', 'pre_layer']):
    for pol, lsyns in syns.groupby('posl_ltype'):
        fig = plt.figure()
        for postyp, pathway in syns.groupby('post_type'):
            if postyp.startswith("L"):
                nsyn = pathway.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
                plt.hist(nsyn, label=postyp, alpha=0.2, bins=nsyn.max())
        plt.legend()
        plt.show()
for (pret, prel), syns in inh_synapses.groupby(['pre_type', 'pre_layer']):
    for pol, lsyns in syns.groupby('postl_ltype'):
        fig = plt.figure()
        for postyp, pathway in syns.groupby('post_type'):
            if postyp.startswith("L"):
                nsyn = pathway.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
                plt.hist(nsyn, label=postyp, alpha=0.2, bins=nsyn.max())
        plt.legend()
        plt.show()
for (pret, prel), syns in inh_synapses.groupby(['pre_type', 'pre_layer']):
    for pol, lsyns in syns.groupby('postl_ltype'):
        fig = plt.figure()
        for postyp, pathway in lsyns.groupby('post_type'):
            if postyp.startswith("L"):
                nsyn = pathway.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
                plt.hist(nsyn, label=postyp, alpha=0.2, bins=nsyn.max())
        plt.legend()
        plt.show()
for (pret, prel), syns in inh_synapses.groupby(['pre_type', 'pre_layer']):
    for pol, lsyns in syns.groupby('postl_ltype'):
        fig = plt.figure()
        for postyp, pathway in lsyns.groupby('post_type'):
            if postyp.startswith("L"):
                nsyn = pathway.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
                plt.hist(nsyn, label=postyp, alpha=0.2, bins=nsyn.max(), density=True)
        plt.legend()
        plt.show()
data = []
for (pre, prel, post, pol), syns in inh_synapses.groupby(['pre_type', 'pre_layer', 'post_type', 'post_layer']):
    nsyn_conn = syns.assign(nsyn=1).groupby(['pre_soma_id', 'post_soma_id'])['nsyn'].count()
    plt.hist(nsyn_conn, bins=nsyn_conn.max(), density=True, alpha=0.2)
    sample = list(nsyn_conn)
    from_ = f'{prel}_{pre}'
    to_ = f'{pol}_{post}'
    if post.startswith("L"):
        to_ = f'{post[:2]}_{PC}'
    mean = np.mean(sample)
    std = np.std(sample)
    size = len(sample)
    data.append({'from': from_, 'to': to_, 'mean': mean, 'std': std, 'size': size, 'sample': ','.join([str(s) for s in sample])})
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
data
synapses_per_connecion.to_csv("nsyn_per_connection.tsv", sep='\t')
synapses_per_connecion = pd.DataFrame(data)
synapses_per_connecion.to_csv("nsyn_per_connection.tsv", sep='\t')
synapses_per_connecion
syn_per_conn_cre = synapses_per_connecion.copy()
syn_per_conn_cre['to'] = [cre_line(to) for t in syn_per_conn_cre['to']]
def cre_line(typ):
    typ = typ.replace("DTC", "SST").replace("ITC", "VIP").replace("PTC", "PV").replace("STC", "REST")
    return typ
syn_per_conn_cre['to'] = [cre_line(to) for t in syn_per_conn_cre['to']]
syn_per_conn_cre['to'] = [cre_line(t) for t in syn_per_conn_cre['to']]
syn_per_conn_cre
syn_per_conn_cre['from'] = [cre_line(t) for t in syn_per_conn_cre['from']]
syn_per_conn_cre
syn_per_conn_cre.to_csv("syn_per_conn_cre.tsv", sep="\t")
synapses_per_connecion
data = []
for (pre, prel, post, pol), syns in inh_synapses.groupby(['pre_type', 'pre_layer', 'post_type', 'posl_ltype']):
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
inh_synapses['postl_ltype']
inh_synapses['post_layer'][inh_synapses['postl_mtype']]
inh_synapses['post_layer'][inh_synapses['postl_ltype']]
inh_synapses['post_layer'][~np.isnan(inh_synapses['postl_ltype'])]
inh_synapses['post_layer'][[s is not None for s in inh_synapses['postl_ltype']]]
inh_synapses.loc[[s is not None for s in inh_synapses['postl_ltype']], 'post_layer'] = [s for s in inh_synapses['postl_ltype'] if s is not None]
inh_synapses
inh_synapses.groupby('post_type')['post_layer'].count()
inh_synapses.groupby('post_type')['post_layer'].value_counts()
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
synapses_per_connecion.to_csv("nsyn_per_connection.tsv", sep='\t')
synapses_per_connecion
pways = inh_synapses.groupby(['pre_type', 'pre_layer', 'post_type', 'post_layer']).apply(lambda df: len(df.groupby(['pre_soma_id', 'post_soma_id']).count()) / (df['pre_soma_id'].nunique(), df['post_soma_id'].nunique()))
pways = inh_synapses.groupby(['pre_type', 'pre_layer', 'post_type', 'post_layer']).apply(lambda df: len(df.groupby(['pre_soma_id', 'post_soma_id']).count()) / (df['pre_soma_id'].nunique() * df['post_soma_id'].nunique()))
pways
pways.reset_index().pivot_table(index=['pre_type', 'pre_layer'], columns=['post_type', 'post_layer'])
plt.heatmap(pways.reset_index().pivot_table(index=['pre_type', 'pre_layer'], columns=['post_type', 'post_layer']))
plt.imshow(pways.reset_index().pivot_table(index=['pre_type', 'pre_layer'], columns=['post_type', 'post_layer']).values)
plt.colorbar()
plt.show()
plt.imshow(pways.reset_index().pivot_table(index=['pre_type', 'pre_layer'], columns=['post_type', 'post_layer']).values)
plt.colorbar()
plt.show()
import seaborn
seaborn.heatmap(pways.reset_index().pivot_table(index=['pre_type', 'pre_layer'], columns=['post_type', 'post_layer']))
plt.show()
seaborn.heatmap(pways.reset_index().pivot_table(index=['pre_layer', 'pre_type'], columns=['post_layer', 'post_type']))
plt.show()
fig, a = plt.subplots(figsize=(15, 15))
seaborn.heatmap(pways.reset_index().pivot_table(index=['pre_layer', 'pre_type'], columns=['post_layer', 'post_type']), ax=a)
plt.show()
fig, a = plt.subplots(figsize=(15, 15))
seaborn.heatmap(pways.reset_index().pivot_table(index=['pre_layer', 'pre_type'], columns=['post_layer', 'post_type']), ax=a)
a.set_xticks(rotation=90)
f.xticks(rotation=90)
fig.xticks(rotation=90)
plt.xticks(rotation=90)
plt.show()
fig, a = plt.subplots(figsize=(15, 15))
seaborn.heatmap(pways.reset_index().pivot_table(index=['pre_layer', 'pre_type'], columns=['post_layer', 'post_type']), ax=a)
plt.xticks(rotation=90)
plt.yticks(rotation=90)
plt.show()
fig, a = plt.subplots(figsize=(15, 15))
seaborn.heatmap(pways.reset_index().pivot_table(index=['pre_layer', 'pre_type'], columns=['post_layer', 'post_type']), ax=a)
plt.yticks(rotation=0)
plt.show()
pways
pways.to_csv("connection_probability_schneider-mizell.csv")
history
