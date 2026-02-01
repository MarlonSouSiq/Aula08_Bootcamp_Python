from etl  import pipeline_calcula_kpi_vendas_consolidado

pasta_argumento: str='data'
formato_de_saida:list=['csv','parquet']

pipeline_calcula_kpi_vendas_consolidado(pasta_argumento,formato_de_saida)


