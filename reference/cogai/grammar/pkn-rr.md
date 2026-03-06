---
source: cogai
path: grammar/pkn-rr.html
type: general
---

[STATEMENTS:]()

`[STATEMENTS](#STATEMENTS) ::= ( [statement](#statement) | [name](#name) ':' [graph](#graph) )*`

referenced by: 

- [graph](#graph)

[statement:]()

`[statement](#statement) ::= ( [property](#property) | [relation](#relation) | [implication](#implication) | [analogy](#analogy) ) ( 'for' [scope](#scope) )? [meta](#meta)?`

referenced by: 

- [STATEMENTS](#STATEMENTS)

[scope:]()

`[scope](#scope) ::= [name](#name) ( ',' [name](#name) )*`

referenced by: 

- [statement](#statement)

[meta:]()

`[meta](#meta) ::= '(' [param](#param) ( ',' [param](#param) )* ')'`

referenced by: 

- [statement](#statement)

[param:]()

`[param](#param) ::= [name](#name)[value](#value)`

referenced by: 

- [meta](#meta)

[property:]()

`[property](#property) ::= [descriptor](#descriptor) 'of' [argument](#argument)[operator](#operator)[referent](#referent)`

referenced by: 

- [condition](#condition)
- [statement](#statement)
- [term](#term)

[descriptor:]()

`[descriptor](#descriptor) ::= [name](#name) | [variable](#variable)`

referenced by: 

- [property](#property)

[argument:]()

`[argument](#argument) ::= [name](#name) | [variable](#variable)`

referenced by: 

- [property](#property)

[operator:]()

`[operator](#operator) ::= 'includes' | 'excludes' | 'is' | [name](#name)`

referenced by: 

- [property](#property)

[value:]()

`[value](#value) ::= [name](#name) | [number](#number)`

referenced by: 

- [param](#param)
- [referent](#referent)

[referent:]()

`[referent](#referent) ::= [value](#value) ( ',' [value](#value) )* | [variable](#variable) | [graph](#graph)`

referenced by: 

- [property](#property)

[relation:]()

`[relation](#relation) ::= [subject](#subject)[relationship](#relationship)[object](#object)`

referenced by: 

- [condition](#condition)
- [statement](#statement)
- [term](#term)

[subject:]()

`[subject](#subject) ::= [name](#name) | [variable](#variable) | [graph](#graph)`

referenced by: 

- [relation](#relation)

[relationship:]()

`[relationship](#relationship) ::= [name](#name) | [variable](#variable)`

referenced by: 

- [relation](#relation)

[object:]()

`[object](#object) ::= [name](#name) | [variable](#variable) | [graph](#graph)`

referenced by: 

- [relation](#relation)

[implication:]()

`[implication](#implication) ::= [terms](#terms) 'implies' [terms](#terms)`

referenced by: 

- [statement](#statement)

[terms:]()

`[terms](#terms) ::= [term](#term) ( 'and' [term](#term) )*`

referenced by: 

- [implication](#implication)

[term:]()

`[term](#term) ::= [property](#property) | [relation](#relation)`

referenced by: 

- [terms](#terms)

[analogy:]()

`[analogy](#analogy) ::= [concept](#concept) ':' [concept](#concept) '::' [concept](#concept) ':' [concept](#concept)`

referenced by: 

- [statement](#statement)

[concept:]()

`[concept](#concept) ::= [name](#name) | [variable](#variable)`

referenced by: 

- [analogy](#analogy)

[QUERY:]()

`[QUERY](#QUERY) ::= [quantifier](#quantifier)[variable](#variable) 'where' [conditions](#conditions) ( 'from' [conditions](#conditions) )?`

no references

[quantifier:]()

`[quantifier](#quantifier) ::= 'no' | 'all' | 'any' | 'few' | 'many' | 'most' | 'which' | 'count'`

referenced by: 

- [QUERY](#QUERY)

[conditions:]()

`[conditions](#conditions) ::= [condition](#condition) ( 'and' [condition](#condition) )*`

referenced by: 

- [QUERY](#QUERY)

[condition:]()

`[condition](#condition) ::= [property](#property) | [relation](#relation)`

referenced by: 

- [conditions](#conditions)

[variable:]()

`[variable](#variable) ::= '?' [name](#name)?`

referenced by: 

- [QUERY](#QUERY)
- [argument](#argument)
- [concept](#concept)
- [descriptor](#descriptor)
- [object](#object)
- [referent](#referent)
- [relationship](#relationship)
- [subject](#subject)

[name:]()

`[name](#name) ::= [id](#id) ( ':' [id](#id) )*`

referenced by: 

- [STATEMENTS](#STATEMENTS)
- [argument](#argument)
- [concept](#concept)
- [descriptor](#descriptor)
- [object](#object)
- [operator](#operator)
- [param](#param)
- [relationship](#relationship)
- [scope](#scope)
- [subject](#subject)
- [value](#value)
- [variable](#variable)

[id:]()

`[id](#id) ::= [letter](#letter) ( [letter](#letter) | [digit](#digit) | '-' )*`

referenced by: 

- [name](#name)

[number:]()

`[number](#number) ::= ( '-' | '+' )? [digit](#digit)+ ( '.' [digit](#digit)* )? ( ( 'e' | 'E' ) ( '-' | '+' )? [digit](#digit)+ )?`

referenced by: 

- [value](#value)

[graph:]()

`[graph](#graph) ::= '{' [STATEMENTS](#STATEMENTS) '}'`

referenced by: 

- [STATEMENTS](#STATEMENTS)
- [object](#object)
- [referent](#referent)
- [subject](#subject)

[letter:]()

`[letter](#letter) ::= 'A' | 'B' | 'C' | 'D' | 'E' | 'F' | 'G' | 'H' | 'I' | 'J' | 'K' | 'L' | 'M' | 'N' | 'O' | 'P' | 'Q' | 'R' | 'S' | 'T' | 'U' | 'V' | 'W' | 'X' | 'Y' | 'Z' | 'a' | 'b' | 'c' | 'd' | 'e' | 'f' | 'g' | 'h' | 'i' | 'j' | 'k' | 'l' | 'm' | 'n' | 'o' | 'p' | 'q' | 'r' | 's' | 't' | 'u' | 'v' | 'w' | 'x' | 'y' | 'z'`

referenced by: 

- [id](#id)

[digit:]()

`[digit](#digit) ::= '0' | '1' | '2' | '3' | '4' | '5' | '6' | '7' | '8' | '9'`

referenced by: 

- [id](#id)
- [number](#number)