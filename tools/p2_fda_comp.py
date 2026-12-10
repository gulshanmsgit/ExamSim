"""FDA / SDA 2027 · Paper 2 · Computer Knowledge – topics KEA asks that the GPSTR Computer Literacy sets do not cover (FDA_PLAN.md §4).
KEA Group-C computer section (Q71–100, 6 papers): hardware, memory, number systems and logic gates ≈6 Q; MS Office and shortcut
keys ≈5 Q; software, OS, DBMS and programming basics ≈5 Q; security, AI and abbreviations ≈3 Q.
References: P. K. Sinha, Computer Fundamentals; Microsoft support pages for Windows and Office keyboard shortcuts.
Questions written fresh in the pattern of KEA computer-knowledge sections (marked PYQ pattern)."""
from packlib import AR, I_II

PYQ = "PYQ pattern (KEA Group-C computer knowledge). "

NUMBERS = [
    ("The binary number 1010 is equal to the decimal number:", ["10", "12", "8", "5"], 0, PYQ + "1×8 + 0×4 + 1×2 + 0×1 = 10."),
    ("The decimal number 25 in binary is:", ["11001", "10101", "11010", "10011"], 0, PYQ + "25 = 16 + 8 + 1 → 11001."),
    ("The hexadecimal number system has base:", ["16", "8", "2", "10"], 0, "Hexadecimal digits are 0–9 and A–F."),
    ("Hexadecimal 'F' stands for the decimal value:", ["15", "16", "14", "12"], 0, "A=10, B=11, C=12, D=13, E=14, F=15."),
    ("The octal number system uses the digits:", ["0 to 7", "0 to 8", "1 to 8", "0 to 9"], 0, "Base 8 uses eight digits, 0–7."),
    ("1 byte is equal to:", ["8 bits", "4 bits", "16 bits", "1024 bits"], 0, PYQ + "A nibble is 4 bits."),
    ("How many kilobytes (KB) make one megabyte (MB) in binary measure?", ["1024", "1000", "512", "2048"], 0, PYQ + "1 MB = 2^10 KB = 1024 KB; 1 KB = 1024 bytes."),
    ("Arrange in increasing order of size: GB, KB, TB, MB", ["KB, MB, GB, TB", "MB, KB, GB, TB", "KB, GB, MB, TB", "TB, GB, MB, KB"], 0, "Each unit is 1024 times the previous one."),
    ("The output of an AND gate is 1 only when:", ["All inputs are 1", "Any one input is 1", "All inputs are 0", "Inputs are different"], 0, PYQ + "AND = logical multiplication."),
    ("Which gate gives output 1 when its inputs are different?", ["XOR", "AND", "NOR", "XNOR"], 0, "XOR (exclusive OR) is 1 for unequal inputs."),
    ("NAND and NOR gates are called universal gates because:", ["Any other gate can be built from them alone", "They are the fastest", "They have three inputs", "They need no power"], 0,
     PYQ + "Every Boolean function can be made from NAND gates only (or NOR gates only)."),
    ("The NOT gate is also called an:", ["Inverter", "Adder", "Encoder", "Buffer"], 0, "It inverts its single input."),
    ("A memory that loses its data when power is lost is called:", ["Volatile memory", "Non-volatile memory", "Secondary memory", "Virtual memory"], 0, PYQ + "RAM is volatile; ROM, SSD and hard disks are non-volatile."),
    ("Which of the following is the fastest memory?", ["Cache memory", "Hard disk", "Main memory (RAM)", "Optical disc"], 0, "Registers and cache sit closest to the CPU."),
    ("BIOS is usually stored in:", ["ROM / flash memory on the motherboard", "RAM", "The hard disk only", "Cache"], 0, "Firmware is kept in non-volatile memory so it runs at start-up."),
    ("Which of these is a secondary storage device?", ["SSD", "RAM", "Cache", "CPU register"], 0, "SSDs and hard disks keep data permanently."),
    ("Consider:\nI. ROM is non-volatile.\nII. RAM is permanent memory.\nWhich is/are correct?", I_II, 0, "RAM is temporary (volatile); only I is correct."),
    ("Consider:\nI. In binary, 1 + 1 = 10.\nII. The 1's complement of 1011 is 0100.\nWhich is/are correct?", I_II, 2,
     "1 + 1 = 2 = 10 in binary; the 1's complement flips every bit, 1011 → 0100. Both are correct."),
    ("Assertion (A): Computers use the binary system internally.\nReason (R): Electronic circuits have two stable states, on and off.", AR, 0,
     "Two states map naturally to 1 and 0; R explains A."),
    ("Match:\na. Bit  b. Nibble  c. Byte  d. Word\n1. 4 bits  2. 8 bits  3. 0 or 1  4. Unit the CPU processes at once",
     ["a-3, b-1, c-2, d-4", "a-1, b-3, c-2, d-4", "a-3, b-2, c-1, d-4", "a-4, b-1, c-2, d-3"], 0, "A word is 16, 32 or 64 bits depending on the processor."),
]

SHORTCUTS = [
    ("Which shortcut copies the selected text?", ["Ctrl + C", "Ctrl + V", "Ctrl + X", "Ctrl + P"], 0, PYQ + "Ctrl+X cuts, Ctrl+V pastes."),
    ("Which shortcut undoes the last action?", ["Ctrl + Z", "Ctrl + Y", "Ctrl + U", "Ctrl + A"], 0, PYQ + "Ctrl+Y redoes."),
    ("In MS Word, Ctrl + B is used to:", ["Make text bold", "Open the Borders menu", "Insert a bullet", "Go to the bottom"], 0, "Ctrl+I italic, Ctrl+U underline."),
    ("In MS Word, which shortcut centres the selected paragraph?", ["Ctrl + E", "Ctrl + C", "Ctrl + L", "Ctrl + R"], 0, PYQ + "Ctrl+L left, Ctrl+R right, Ctrl+J justify."),
    ("Which function key opens Help in most Windows programs?", ["F1", "F2", "F5", "F12"], 0, PYQ + "F1 = Help."),
    ("In Windows File Explorer, F2 is used to:", ["Rename the selected file", "Delete the file", "Refresh", "Open properties"], 0, "F5 refreshes; Alt+Enter opens properties."),
    ("In MS PowerPoint, F5 is used to:", ["Start the slide show from the first slide", "Save the file", "Insert a new slide", "Spell-check"], 0,
     PYQ + "Shift+F5 starts from the current slide."),
    ("In MS Word, F7 is used to:", ["Check spelling and grammar", "Print", "Save as", "Open a file"], 0, "F12 opens 'Save As'."),
    ("Which shortcut closes the active window or program in Windows?", ["Alt + F4", "Ctrl + F4", "Shift + Delete", "Alt + Tab"], 0, PYQ + "Alt+Tab switches between open programs."),
    ("Shift + Delete in Windows:", ["Deletes the file permanently without sending it to the Recycle Bin", "Moves the file to the Recycle Bin", "Copies the file", "Renames the file"], 0,
     "Shift+Delete bypasses the Recycle Bin."),
    ("Windows key + D:", ["Shows the desktop", "Opens File Explorer", "Locks the computer", "Opens Settings"], 0, "Win+E File Explorer, Win+L lock, Win+I Settings."),
    ("In MS Excel, which key edits the active cell?", ["F2", "F4", "F9", "F11"], 0, "F4 repeats the last action or toggles absolute references; F11 makes a chart."),
    ("In MS Word, Ctrl + Enter inserts a:", ["Page break", "Line break", "Table", "Footnote"], 0, PYQ + "Shift+Enter inserts a line break."),
    ("The full form of 'URL' is:", ["Uniform Resource Locator", "Universal Resource Link", "Uniform Retrieval Locator", "Unified Resource Language"], 0, PYQ + "A URL is a web address."),
    ("The full form of 'PDF' is:", ["Portable Document Format", "Printable Document File", "Public Data Format", "Portable Data File"], 0, "Developed by Adobe."),
    ("The full form of 'GUI' is:", ["Graphical User Interface", "General User Input", "Graphic Unit Interface", "Guided User Interaction"], 0, "Windows and macOS are GUIs."),
    ("Match the shortcut with its action:\na. Ctrl + S  b. Ctrl + P  c. Ctrl + F  d. Ctrl + A\n1. Find  2. Select all  3. Save  4. Print",
     ["a-3, b-4, c-1, d-2", "a-4, b-3, c-1, d-2", "a-3, b-4, c-2, d-1", "a-1, b-4, c-3, d-2"], 0, "Standard Windows and Office shortcuts."),
    ("Consider:\nI. Ctrl + N opens a new document.\nII. Ctrl + O opens an existing document.\nWhich is/are correct?", I_II, 2, "Both are standard Office shortcuts."),
    ("Consider:\nI. Ctrl + H in MS Word opens Find and Replace.\nII. Ctrl + K in MS Word inserts a hyperlink.\nWhich is/are correct?", I_II, 2,
     "Ctrl+H = Replace, Ctrl+K = hyperlink; both are correct."),
    ("Assertion (A): Pressing Ctrl + Alt + Delete in Windows opens the security options screen.\nReason (R): From that screen you can lock the PC, switch user or open Task Manager.", AR, 0,
     "Both are true and R describes what the screen is for."),
]

DBMS_SOFT = [
    ("DBMS stands for:", ["Database Management System", "Data Backup Management Software", "Digital Base Memory System", "Database Monitoring Service"], 0, PYQ + "Examples: MySQL, Oracle, MS Access."),
    ("In a relational database, a row of a table is also called a:", ["Tuple (record)", "Attribute (field)", "Domain", "Schema"], 0, PYQ + "A column is an attribute or field."),
    ("A field that uniquely identifies each record in a table is the:", ["Primary key", "Foreign key", "Candidate value", "Index name"], 0, PYQ + "A primary key cannot be NULL or repeated."),
    ("A field in one table that refers to the primary key of another table is a:", ["Foreign key", "Super key", "Composite key", "Sort key"], 0, "Foreign keys link related tables."),
    ("Which SQL command is used to fetch data from a table?", ["SELECT", "UPDATE", "INSERT", "DELETE"], 0, PYQ + "SELECT … FROM … WHERE …"),
    ("Which of these is a DDL (Data Definition Language) command?", ["CREATE", "SELECT", "INSERT", "UPDATE"], 0, "CREATE, ALTER, DROP define structure; INSERT/UPDATE/DELETE are DML."),
    ("MS Access is an example of:", ["A database program", "A spreadsheet", "A web browser", "An operating system"], 0, "It is part of some editions of Microsoft Office."),
    ("Software that controls the hardware and runs other programs is called:", ["System software", "Application software", "Utility only", "Firmware only"], 0, PYQ + "Operating systems are system software."),
    ("Which of these is application software?", ["MS Word", "Windows 11", "BIOS", "Device driver"], 0, "Application software does a user task."),
    ("Software whose source code is freely available to view and change is:", ["Open-source software", "Proprietary software", "Shareware", "Malware"], 0, PYQ + "Examples: Linux, LibreOffice, Firefox."),
    ("A program that translates a whole high-level program into machine code before running it is a:", ["Compiler", "Interpreter", "Assembler", "Loader"], 0,
     PYQ + "An interpreter translates and runs line by line; an assembler translates assembly language."),
    ("Which of these is a low-level language?", ["Assembly language", "Python", "Java", "C++"], 0, "Machine and assembly languages are low-level."),
    ("A step-by-step procedure to solve a problem is called an:", ["Algorithm", "Interpreter", "Icon", "Instruction set"], 0, "A flowchart shows an algorithm as a diagram."),
    ("ERP software is used to:", ["Integrate an organisation's processes such as finance, HR and stores in one system", "Edit photos", "Browse the web", "Write C programs"], 0,
     "ERP = Enterprise Resource Planning; SAP and Oracle are examples."),
    ("Storing files and running software on remote servers over the internet is called:", ["Cloud computing", "Grid printing", "Batch processing", "Offline computing"], 0,
     PYQ + "Google Drive and Microsoft OneDrive are cloud services."),
    ("Which of these is a cloud storage service?", ["Google Drive", "MS Paint", "Notepad", "BIOS"], 0, "Others: OneDrive, Dropbox, DigiLocker."),
    ("Match:\na. Linux  b. MySQL  c. Python  d. Chrome\n1. Programming language  2. Operating system  3. Web browser  4. Database",
     ["a-2, b-4, c-1, d-3", "a-4, b-2, c-1, d-3", "a-2, b-1, c-4, d-3", "a-3, b-4, c-1, d-2"], 0, "Each is a well-known example of its kind."),
    ("Consider:\nI. A primary key may contain duplicate values.\nII. A table can have only one primary key.\nWhich is/are correct?", I_II, 1,
     "A primary key must be unique and not null; a table has one primary key (possibly of several columns). Only II is correct."),
    ("Consider:\nI. An interpreter executes a program line by line.\nII. A compiler produces an object/executable file.\nWhich is/are correct?", I_II, 2, "Both describe them correctly."),
    ("Assertion (A): Data redundancy is reduced in a DBMS compared to separate files.\nReason (R): A DBMS stores shared data centrally and links tables by keys.", AR, 0,
     "Central storage and key links avoid repeating the same data; R explains A."),
]

TOPICS = {
    "Number Systems, Logic Gates and Memory": [("1 · Number Systems, Memory Units and Logic Gates", NUMBERS)],
    "Shortcut Keys, Function Keys and Abbreviations": [("1 · Windows and Office Shortcuts, Function Keys and Abbreviations", SHORTCUTS)],
    "DBMS, Software and Programming Basics": [("1 · DBMS, Types of Software, Translators, ERP and Cloud", DBMS_SOFT)],
}
