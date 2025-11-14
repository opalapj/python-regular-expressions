import re


# . (Dot.)
# In the default mode, this matches any character except a newline.
# If the DOTALL flag has been specified, this matches any character including a newline.
# string = 'fooxbar'
# string = 'foo\nbar'
# pattern = r'foo.bar'


# \A
# ^ - similar; in MULTILINE mode also matches immediately after each newline.
# Matches the start of the string.
# string = 'foo\\bar'
# string = 'bar\nfoo\\'
# pattern = r'\Afoo'
# pattern = r'^foo'  # in MULTILINE mode also matches 'foo' in 'bar\nfoo\\'


# \Z
# $ - similar; in MULTILINE mode also matches before a newline.
# Matches the end of the string or just before the newline at the end of the string.
# string = 'foo\\bar'
# string = 'bar\nfoo\\'  # Works in multiline mode.
# pattern = r'bar\Z'
# pattern = r'bar$'  # in MULTILINE mode also matches 'bar' in 'bar\nfoo\\'


# *
# Matches zero or more repetitions of the preceding regex.
# ab* will match 'a', 'ab', or 'a' followed by any number of 'b's.


# +
# Matches one or more repetitions of the preceding regex.
# ab+ will match 'a' followed by any non-zero number of 'b's; it will not match just 'a'.


# ?
# Matches zero or one repetitions of the preceding regex.
# ab? will match either 'a' or 'ab'.


# *?, +?, ??
# Adding ? after the quantifier makes it perform the match in non-greedy or minimal fashion.
# string = '%<foo> <bar> <baz>%'
# pattern = r'<.*>'  # Match: '<foo> <bar> <baz>' Span: (1, 18)
# pattern = r'<.*?>'  # Match: '<foo>' Span: (1, 6)


# *+, ++, ?+
# Adding ? after the quantifier makes it perform the match in possessive fashion.
# string = 'aaaa'
# pattern = r'a*a'  # Greedy 'a*' matches 3 'a's and leave last one for 'a' pattern.
# pattern = r'a*?a'  # Minimal 'a*?' matches 0 'a' and leave first one for 'a' pattern.
# pattern = r'a*+a'  # Possessive 'a*+' matches all possible 'a's and does not leave anything for 'a' pattern.

# pattern = r'a+a'  # Greedy 'a+' matches 3 'a's and leave last one for 'a' pattern.
# pattern = r'a+?a'  # Minimal 'a+?' matches 1 'a' and leave second one for 'a' pattern.
# pattern = r'a++a'  # Possessive 'a++' matches all possible 'a's and does not leave anything for 'a' pattern.

# pattern = r'a?a'  # Greedy 'a?' matches 1 'a' and leaves second one for 'a' pattern.
# pattern = r'a??a'  # Minimal 'a??' matches 0 'a' and leaves first one for 'a' pattern.
# pattern = r'a?+a'  # Possessive 'a?+' matches 1 'a' and leaves second one for 'a' pattern.


# {m}
# Matches exactly m repetitions of the preceding regex.


# {m,n}
# Matches any number of repetitions of the preceding regex from m to n, inclusive.
# Omitting m specifies a lower bound of zero, and omitting n specifies an infinite upper bound.


# {m,n}?
# Causes the resulting RE to match from m to n repetitions of the preceding RE,
# attempting to match as few repetitions as possible.


# {m,n}+
# string = 'aaaaaa'
# pattern = r'a{3,5}aa'  # Greedy 'a{3,5}+' matches 4 'a's and leave last two for 'aa' pattern.
# pattern = r'a{3,5}?aa'  # Minimal 'a{3,5}?' matches 3 'a' and leave 4th and 5th for 'aa'.
# pattern = r'a{3,5}+aa'  # Possessive 'a{3,5}+' matches all possible 'a's (-5), 1st 'a' pattern matches 6th a, and 2nd 'a' pattern fails.


# \
# Removes the special meaning of a metacharacter.
# string = 'foo.bar'
# pattern = r'\.'

# To match backslashes:
# string = 'foo\\bar'  # equal to 'foo\\ar', so it has to be escaped by:
# pattern = r'\\'


# []
# Characters can be listed individually, e.g. [amk] will match 'a', 'm', or 'k'.
# string = 'foobarqux'
# pattern = r'ba[artz]'

# Ranges of characters can be indicated by giving two characters and separating them by a '-'.
# string = '--- a0 ---'
# pattern = r'[0-9a-fA-f]'  # matches any hexadecimal digit character
#  If - is escaped (e.g. [a\-z]) or if it's placed as the first or last character (e.g. [-a] or [a-]), it will match a literal '-'.
# string = '123-456'
# pattern = r'[-abc]'  # or [abc-], [ab\-c], but not:

# Characters that are not within a range can be matched by complementing the set.
# If the first character of the set is '^', all the characters that are not in the set will be matched.
# string = '12345foo'
# pattern = r'[^0-9]'  # matches any character that isn't a digit
# ^ has no special meaning if it's not the first character in the set.
# string = 'foo^bar:baz#qux'
# pattern = r'[#^]'

# If you want to include a literal ']' in a character class, then you can place it as the first character or escape it with backslash:
# string = 'foo[1]'
# pattern = r'[][]'  # or [\[\]]

# Other regex metacharacters lose their special meaning inside a character class:
# string = '123*456'
# pattern = r'[)*+|]'


# |
# A|B, where A and B can be arbitrary REs, creates a regular expression that will match either A or B.
# string = 'barbara'
# pattern = r'foo|bar|baz'


# (...)
# Defines a subexpression or group.
# string = 'foo bar baz'
# pattern = r'(foo).*(baz)'


# (?aiLmsux)
# string = 'bar\nfoo\\'
# pattern = r'^foo'
# pattern = r'(?m)^foo'


# (?:...)
# A non-capturing version of regular parentheses.
# You may have a situation where you need this grouping feature, but you don't
# need to do anything with the value later, so you don't really need to capture it.
# string = 'foo bar bar baz'
# pattern = r'(foo)(\s?bar\s?){0,3}(baz)'  # Returns all matched groups.
# pattern = r'(foo)(?:\s?bar\s?){0,3}(baz)'  # Returns all matched groups expect for (?:\s?bar\s?).
# pattern = r'(foo)(?:\s?(bar)\s?){0,3}(baz)'  # Playing with nested groups.


# (?aiLmsux-imsx:...)
# string = 'adolf schön'
# pattern = r'(?a:\w+\s?)+'
# pattern = r'(?a:\w+\s?)(?u:\w+\s?)'


# (?>...)
# Atomic groups.
# Example: in string, find and return with named group number greater than or equal to 100.
# string = '10000'
# string = '01000'
# string = '00100'
# string = '00010'
# pattern = r'(?P<number>\d{3,})'  # Fails on '01000', returns whole string.
# pattern = r'0*(?P<number>\d{3,})'  # Fails on '00010', returns '010'. Finds all preceding '0's, but then backtracks to assign one '0' to d{3,} pattern.
# pattern = r'(?>0*)(?P<number>\d{3,})'  # First matches all preceding '0's with (?>0*) patter (as separate regular expression) and then try to match d{3,} pattern.
# pattern = r'0*+(?P<number>\d{3,})'  # The same result with possessive '0*+'.


# (?P<name>...)
# string = 'foo bar baz'
# pattern = r'(?P<first>foo).*(?P<second>baz)'  # match.group('first') etc.


# (?P=name)
# A backreference to a named group; it matches whatever text was matched by the earlier group named name.
# string = 'foo bar foo bar'
# pattern = r'(?P<foo_group>foo).*(?P=foo_group)'


# (?#...) - comment
# pattern = r'[dz](?# try to catch this)'
# string = 'xyzdef'


# (?=...) - positive lookahead assertion
# Matches if ... matches next, but the portion of the search string that matches ... isn't consumed, and it isn't part of the returned match object.
# pattern = r'Isaac(?=\sAsimov)'
# string = 'Isaac Asimov'


# (?!...) - negative lookahead assertion
# Matches if ... doesn't match next.
# pattern = r'Isaac(?!\sAsimov)'
# string = 'Isaac Asimov'


# (?<=...) - positive lookbehind assertion
# Matches if the current position in the string is preceded by a match for ... that ends at the current position.
# pattern = r'(?<=abc)def'
# string = 'abcdef'


# (?<!...) - negative lookbehind assertion
# Matches if the current position in the string is not preceded by a match for ....
# pattern = r'(?<!abc)def'
# string = 'xyzdef'


# (?(id/name)yes-pattern|no-pattern)
# Will try to match with yes-pattern if the group with given id or name exists,
# and with no-pattern if it doesn't. no-pattern is optional and can be omitted.
# string = 'foo bar bar baz'
# pattern = r'(<)?(\w+@\w+(?:\.\w+)+)(?(1)>|$)'  # email matching pattern
# string = '<user@host.com>'
# string = 'user@host.com'
# string = '<user@host.com'  # Still matches only 'user@host.com'.


# \number
# Matches the contents of the group of the same number.
# string = 'foo bar foo bar'
# pattern = r'(foo).*\1'


# \w
# \W - opposite
# Matches Unicode word characters; this includes all Unicode alphanumeric characters
# (as defined by str.isalnum()), as well as the underscore (_).
# string = '#(.a$@&'
# pattern = r'\w'


# \d
# \D - opposite
# Matches any decimal digit character.
# string = 'abc4def'
# pattern = r'\d'


# \s
# \S - opposite
# Matches Unicode whitespace characters (which includes [ \t\n\r\f\v], and also
# many other characters, for example the non-breaking spaces mandated by typography rules in many languages).
# string = 'foo\nbar baz'
# pattern = r'\s'


# \b
# Matches the empty string (''), but only at the beginning or end of a word.
# Note that formally, \b is defined as the boundary between a \w and a \W character
# string = 'foo.bar'
# pattern = r'\bbar'  # Match: 'bar', because '.b' means '\W\w' in regex, so '' is at the beginning of a word.
# pattern = r'\b\.bar'  # Match: '.bar', because 'o.' means '\w\W' in regex,  so '' is at the end of a word.


# \B
# Matches the empty string (''), but only when it is not at the beginning or end of a word.
string = "fooxbar"
pattern = r"\Bbar"


print(f"{string = }")
# for pos, ch in enumerate(string):
#     print(f"{pos:3} | {ch!r:5} | {bytes(ch, 'utf-8').hex()}")
print(f"{pattern = }")
match = re.search(
    string=string,
    pattern=pattern,
    # flags=re.MULTILINE,
)
if match:
    print(
        f"Whole match: {match.group()!r}"
    )  # Match.group() without arguments returns whole match.
    print(
        f"Whole match span: {match.span()}"
    )  # Match.span() without arguments returns span of whole match.
    print(
        f"Matched groups: {match.groups()!r}"
    )  # Returns a tuple containing all the subgroups of the match
    print(
        f"Matched named groups: {match.groupdict()!r}"
    )  # Returns a tuple containing all the subgroups of the match
else:
    print("Try again!")
