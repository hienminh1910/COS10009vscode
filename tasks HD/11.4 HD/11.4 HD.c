#include <stdio.h>
#include <string.h>
#include "terminal_user_input.h"

#define LOOP_COUNT 60

void print_silly_name(my_string name)
{
    int i = 0;

    printf(" %s is a", name.str);

    while (i < LOOP_COUNT)
    {
        printf(" silly");
        i = i + 1;
    }

    printf(" name!\n");
}

int main()
{
    my_string name;

    name = read_string("What is your name? ");

    printf("\nYour name");

    if (strcmp(name.str, "Trung Doan") == 0)
    {
        printf(" is an AWESOME name!\n");
    }
    else
    {
        print_silly_name(name);
    }

    return 0;
}