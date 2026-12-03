"""
Vigenère Cipher Cracker

Attempts to recover plaintext from English text
encrypted with the Vigenère cipher, 
without knowing the key.

Method:
For every possible key length (within a range), splits up the text into chunks each enciphered with the same cipher alphabet.
Then, counts the frequencies of letters in each chunk and sorts it in ascending order.
If all frequencies are within tolerance of standard english letter frequencies (sorted ascending),
then the key length is promising so guesses the shifts by mapping the most common letter to 'e', then applies them to
the cipher text and outputs the result.
Otherwise, move on to the next key length.

Usage:
    python vigenere_cracker.py

    Take first sensible output as plaintext.

Limitations:
    - Assumes  plaintext is in English.
    - Only processes the english alphabet letters in the input
    - Short ciphertexts or long keys may give wrong results.
    - For learning purposes only.
    - Highly unusual frequencies may give wrong results

Author: Rehan Raposo
"""



# -- Constants -- 
alphabet="abcdefghijklmnopqrstuvwxyz"
frequencies = sorted([8.04,1.48,3.34,3.82,12.49,2.40,1.87,5.05,7.57,0.16,0.54,4.07,2.51,7.23,7.64,2.14,0.12,
                      6.28,6.51,9.28, 2.73,1.05,1.68,0.23,1.66,0.09]) # Sorted list of english letter frequencies
"""
Relative tolerance is related to how far it can deviate as a proportion of the letters english frequency 
eg.8.04 x (1 - relative_tolerance) < frequency[1] < 8.04 x (1 + relative_tolerance) 
where 8.04 is from the standard frequencies list.

Absolute tolerance is how many percentage points the frequency of the letter can deviate.
"""
relative_tolerance = 0.25
absolute_tolerance = 1

#-- Helper Functions --

# Guesses the shift from the most common letter in the given text and assuming it is 'e'
def get_shift(text):
    # Populates a list of frequencies
    text_frequencies = []
    length = len(text)
    for i in alphabet:
        text_frequencies.append(text.count(i) * 100 / length)
    # Gets the shift by assuming that most common letter is e
    return 4 - (text_frequencies.index(max(text_frequencies)))

# Applies any shift to a given text
def shifter(text: str, shift = 0):
    if shift == 0:
        shift = get_shift(text)
    shift = shift % 26
    plain_text = []
    conversion_table = dict(zip(list(alphabet),
                                list(alphabet[shift:]+alphabet[:shift]))) # Builds conversion table to use
    # Replaces every letter in the text
    for l in text:
        plain_text.append(conversion_table[l])

    return "".join(plain_text)

"""
Counts frequency of letters in text and compares to standard english letter frequencies. 
If it is within tolerance, returns True.
Otherwise, returns False
"""
def frequency_analysis(text):
    text_frequencies = []
    length = len(text)

    for i in alphabet:
        text_frequencies.append(text.count(i) * 100 / length )
    text_frequencies = sorted(text_frequencies)

    for i in range(26):
        if (text_frequencies[i] > (1+relative_tolerance) * frequencies[i]
                and text_frequencies[i] > frequencies[i] + absolute_tolerance
                or text_frequencies[i] < (1 - relative_tolerance) * frequencies[i] / 100
                and text_frequencies[i] < frequencies[i] - absolute_tolerance):
            return False
    return True

# --Main--
def main():
    # Cleans cipher text
    cipher_text = "".join(list(filter(lambda x: x.isalpha(), input("Cipher Text: ")))).lower()

    max_key_length = 12 # To be adjusted as needed

    # Applies the method using above functions when required
    for i in range(1, max_key_length + 1):
        individual_cipher_text_list = []
        for j in range(i):
            temp_list = [cipher_text[l] for l in range(j, len(cipher_text), i)]
            individual_cipher_text_list.append(temp_list)

        if all(map(frequency_analysis, individual_cipher_text_list)):
            print(f"Promising (Current Key length = {i}")
            output_texts = list(map(shifter, individual_cipher_text_list))
            output_text = []
            for k in range(max(list(map(len, output_texts)))):
                for l in output_texts:
                    try:
                        output_text.append(l[k])
                    except:
                        pass
            print("".join(output_text))


if __name__ == "__main__":
    main()
