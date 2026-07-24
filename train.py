from recbole.quick_start import run_recbole

run_recbole(
    model='ItemKNN',
    dataset='combined',
    config_dict={
        'data_path': 'dataset',
        'epochs': 10,
        'train_batch_size': 2048,
        'eval_step': 1
    }
)