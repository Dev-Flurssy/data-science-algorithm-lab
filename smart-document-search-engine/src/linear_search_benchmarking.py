import timeIt

queries = [
    "Python",
    "machine learning",
    "algorithm",
    "quantum computing"
]

number_of_runs = 1000

for query in queires:

    execution_times = timeIt.repeat(
        lambda: linear_search(documents, query),
        repeat=5,
        number=number_of_runs 
    )

    best_time = min( execution_times)
    average_time =  best_time/number_of_runs

    print(f'Query: {query}')
    print(f'Total time: {best_time:.6f}')
    print(f'Average Time: {average_time:.6f}')