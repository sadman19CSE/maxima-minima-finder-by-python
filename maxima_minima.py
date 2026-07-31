import math
from sympy import symbols, sympify, lambdify


def evaluate_function(function_str, x_values):

    x = symbols("x")
    expr = sympify(function_str)

    f = lambdify(x, expr, "math")

    y_values = []

    for value in x_values:
        y_values.append(f(value))

    return y_values



def create_x_values(start, end, step):

    values = []

    x = start

    while x <= end:
        values.append(round(x, 6))
        x += step

    return values



def find_maxima_minima(function_str, start, end, step):

    x_values = create_x_values(
        start,
        end,
        step
    )

    y_values = evaluate_function(
        function_str,
        x_values
    )


    derivative = []


    for i in range(len(y_values)):

        if i == 0:
            d = (y_values[i+1]-y_values[i])/step

        elif i == len(y_values)-1:
            d = (y_values[i]-y_values[i-1])/step

        else:
            d = (y_values[i+1]-y_values[i-1])/(2*step)

        derivative.append(d)



    table = []

    for i in range(len(x_values)):

        table.append({

            "x": x_values[i],

            "f(x)": round(y_values[i],6),

            "f'(x)": round(derivative[i],6)

        })



    maxima = []
    minima = []


    for i in range(1,len(derivative)):


        if derivative[i-1] > 0 and derivative[i] < 0:

            maxima.append(
                (
                    x_values[i],
                    y_values[i]
                )
            )


        elif derivative[i-1] < 0 and derivative[i] > 0:

            minima.append(
                (
                    x_values[i],
                    y_values[i]
                )
            )


    return table, maxima, minima