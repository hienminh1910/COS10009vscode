#ifndef TERMINAL_USER_INPUT_H
#define TERMINAL_USER_INPUT_H

typedef struct my_string
{
    char str[256];
} my_string;

my_string read_string(const char* prompt);

int read_integer(const char* prompt);

int read_integer_range(const char* prompt, int min, int max);

double read_double(const char* prompt);

#endif