#!/usr/bin/env python3

table = 0
while table <= 10:
    print(f"Table of {table}:")
    mult = 0
    row = ""
    while mult <= 10:
        if mult == 0:
            row = f"{table * mult}"
        else:
            row += f" {table * mult}"
        mult += 1
    print(row)
    table += 1
