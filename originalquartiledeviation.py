def interpolate(lower_bound, interval_width, cumulative_freq_before, freq, count):
    return lower_bound + ((count - cumulative_freq_before) * interval_width / freq)

def get_data_from_user():
    data = []
    frequencies = []
    print("Enter your data (e.g., '10', '20-30') and frequencies, type 'done' to finish:")
    while True:
        input_data = input("Enter a value or class interval: ")
        if input_data.lower() == 'done':
            break
        try:
            if '-' in input_data:
                lower, upper = map(float, input_data.split('-'))
                data.append((lower, upper))
            else:
                data.append((float(input_data), float(input_data) + 1))
            frequency = int(input("Enter the frequency for this value or interval: "))
            frequencies.append(frequency)
        except ValueError:
            print("Invalid input, please try again.")
            continue
    return data, frequencies

def calculate_cumulative_frequencies(frequencies):
    cumulative_freq = []
    cumulative_sum = 0
    for freq in frequencies:
        cumulative_sum += freq
        cumulative_freq.append(cumulative_sum)
    return cumulative_freq

if __name__ == "__main__":
    data, frequencies = get_data_from_user()
    cumulative_freq = calculate_cumulative_frequencies(frequencies)

    total_values = cumulative_freq[-1]
    positions = {'Q1': 0.25 * total_values, 'Q3': 0.75 * total_values}
    quartiles = {}

    for key, position in positions.items():
        for i, cum_freq in enumerate(cumulative_freq):
            if position <= cum_freq:
                if i == 0:
                    prev_cum_freq = 0
                else:
                    prev_cum_freq = cumulative_freq[i-1]
                quartiles[key] = interpolate(data[i][0], data[i][1] - data[i][0], prev_cum_freq, frequencies[i], position)
                break

    quartile_deviation = (quartiles['Q3'] - quartiles['Q1']) / 2

    print(f"The first quartile (Q1) is: {quartiles['Q1']}")
    print(f"The third quartile (Q3) is: {quartiles['Q3']}")
    print(f"The quartile deviation for the dataset is: {quartile_deviation}")
    print("Cumulative Frequencies:")
    print(cumulative_freq)
    
