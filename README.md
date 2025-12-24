🔐 Encroption – Polyalphabetic Emoji Cipher

ABSTRACT
Encroption is a cryptography-based academic project that demonstrates the working of a polyalphabetic cipher (Vigenère cipher) combined with modern emoji-based visual encoding. The system encrypts plaintext using a repeating key mechanism and converts the resulting ciphertext into Unicode emojis, making the encrypted output visually abstract and difficult to interpret without the correct key. The project includes a secure, dark-themed graphical user interface (GUI) developed in Python, aimed at improving usability while preserving classical cryptographic principles.

Chapter 1: INTRODUCTION
Cryptography plays a crucial role in securing digital communication. Classical encryption techniques, such as substitution ciphers, form the foundation of modern cryptographic systems. Polyalphabetic ciphers improve security by using multiple substitution alphabets rather than a single fixed mapping.
Encroption explores this concept by implementing the Vigenère cipher and enhancing it with emoji encoding to provide an additional layer of obfuscation and visualization.

Chapter 2: REQUIREMENTS SPECIFICATION
Hardware Requirements
Processor: Intel i3 or above
RAM: 4 GB or higher
Storage: Minimum 100 MB free space
Software Requirements
Operating System: Windows 10/11
Programming Language: Python 3.x
Libraries: Tkinter (GUI), Unicode support
Development Environment: VS Code / Any Python IDE

Chapter 3: DETAILED DESIGN
The system follows a modular design consisting of two major components:
Cipher Module
Implements the Vigenère polyalphabetic encryption and decryption
Preserves spaces and non-alphabetic characters
Converts encrypted characters into emojis using a fixed Unicode mapping
GUI Module
Provides user interaction
Hides the encryption key for security
Displays emoji ciphertext using a Unicode-capable font
Allows copying encrypted emojis and inspecting Unicode code points

Chapter 4: IMPLEMENTATION
The project is implemented in Python.
Encryption is performed using the Vigenère cipher where the key is cyclically repeated to match the plaintext length.
The encrypted text is mapped to emojis based on character indices (A–Z).
A dark-themed GUI is created using Tkinter with red and yellow accent colors for better visual clarity and user experience.

Chapter 5: TESTING
The system was tested using multiple plaintext and key combinations.
Correct encryption and decryption were verified
Space preservation was validated
Unicode emoji rendering and clipboard functionality were tested
Incorrect or empty inputs were handled using error messages
All test cases produced accurate and expected results.

Chapter 6: SNAP SHOTS
This chapter includes screenshots of:
Main application interface
Encryption process
Emoji-based ciphertext output
Decryption result
Unicode code-point inspection
(Screenshots can be added here for documentation and submission purposes.)

Chapter 7: CONCLUSION
Encroption successfully demonstrates the working of a polyalphabetic cipher in a modern and visually engaging way. By combining classical cryptographic techniques with emoji encoding and a secure GUI, the project enhances understanding of encryption concepts while maintaining usability. It serves as an effective educational tool for cryptography students.

Chapter 8: FUTURE ENHANCEMENTS
Support for multiple cipher algorithms (Playfair, OTP, Caesar)
File encryption using emoji encoding
Cross-platform GUI using modern frameworks
Key strength analysis and entropy visualization
Network-based encrypted communication
