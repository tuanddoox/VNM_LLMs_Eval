import json
import os.path
import statistics
# _file = "0_deg_sequences"
# _file = "1_deg_sequences"
# _file = "2_deg_sequences"
# _file = "3_deg_sequences"
_file = "4_deg_sequences"

_input_file = _file + '.json'
_output_file = _file + '_out.json'
if not os.path.isfile(_output_file):
    with open(_input_file, 'r') as handle:
        _data = [json.loads(line) for line in handle]
    for _case in _data:
        _case["decision"] = 0
    with open(_output_file, 'w') as f:
        json.dump(_data, f)
with open(_output_file, 'r') as file:
    _data = json.load(file)
for _case in _data:
    try:
        if _case["decision"] == 0:
            print("")
            print("########################################################")
            print(f"tree: {_case["tree"]}")
            print(f"degree: {_case["degree"]}")
            print(f"initial_terms: {_case["initial_terms"]}")
            print(f"series_input: {_case["series_input"]}")
            print(f"series_to_predict: {_case["series_to_predict"]}")
            print(f"n_inputs_points_calculated: {_case["n_inputs_points_calculated"]}")
            _case["decision"] = int(input("Decision: "))
            if _case["decision"]<1 or _case["decision"]>3:
                _case["decision"] = 0
            _input = _case["series_input"]
            _predict = _case["series_to_predict"]
            _stat = {
                "min_input": min(_input),
                "min_predict": min(_predict),
                "max_input": max(_input),
                "max_predict": max(_predict),
                "length_input": len(_input),
                "std_input": statistics.stdev(_input),
                "std_predict": statistics.stdev(_predict)
            }
            _case["statistics"] = _stat
            with open(_output_file, 'w') as f:
                json.dump(_data, f, indent=4)
    except Exception as _error:

        print(_case)
        break

