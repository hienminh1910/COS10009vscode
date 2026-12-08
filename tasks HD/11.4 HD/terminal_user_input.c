#include <stdio.h>
#include "terminal_user_input.h"

my_string read_string(const char* prompt)
{
    my_string result;
    printf("%s", prompt);
    scanf(" %255[^\n]%*c", result.str);
    return result;
}

int read_integer(const char* prompt)
{
    my_string line;
    int result;
    char temp;

    line = read_string(prompt);

    while (sscanf(line.str, " %d %c", &result, &temp) != 1)
    {
        printf("Please enter a whole number.\n");
        line = read_string(prompt);
    }

    return result;
}

int read_integer_range(const char* prompt, int min, int max)
{
    int result = read_integer(prompt);

    while (result < min || result > max)
    {
        printf("Please enter a number between %d and %d\n", min, max);
        result = read_integer(prompt);
    }

    return result;
}

double read_double(const char* prompt)
{
    my_string line;
    double result;
    char temp;

    line = read_string(prompt);

    while (sscanf(line.str, " %lf %c", &result, &temp) != 1)
    {
        printf("Please enter a number.\n");
        line = read_string(prompt);
    }

    return result;
}