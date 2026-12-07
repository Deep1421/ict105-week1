ICT105 — Worksheet 1: Python Setup and Fundamentals
Student: Deep Patel
Unit: ICT105 Programming Principles — Summer 2026/27
Learning session: 7 December 2026
Coverage: Worksheet 1, just for me to remember what i have done in workshop 1 

This repository records my first ICT105 Python exercises. I set up my development tools, ran a Python script, saved code with Git and uploaded it to GitHub. I then practised variables, data types, calculations, type conversion, strings and comparisons.
1. Tools and setup
Tool	What I use it for
Python	Executes the instructions in my .py files.
Visual Studio Code	Writes, saves and runs my code.
Microsoft Python extension	Adds Python support to VS Code.
PowerShell terminal	Runs commands on my Windows laptop.
.venv virtual environment	Keeps this project's Python packages separate from other projects.
Git	Tracks changes and saves versions locally.
GitHub	Hosts my Git repository online.


My setup checks showed Python 3.14.3 and Git 2.46.0.windows.1. Other compatible versions can also run these exercises.

Commands used to check the installations:
python --version
git --version
I created the virtual environment using Python: Create Environment → Venv in VS Code, then selected its Python interpreter. When (.venv) appears at the terminal prompt, the environment is active.

My first program was saved as hello.py:
print("Hello, world!")
Output:
Hello, world!
print() displays information in the terminal. Saving the file with Ctrl + S ensures Python runs my latest changes.
2. My worksheet code screenshot
The screenshot below shows the code I wrote during the session. The example later in this README keeps the same calculations and sequence, with clearer comments and unnecessary standalone type() calls removed.

3. Variables and data types
a = 15
b = 12
print(type(a))
print(type(b))
= assigns a value to a name. Python determines the value's type automatically. Both values are whole numbers, so both types are int.
<class 'int'>
<class 'int'>
Type	Meaning	Example
int	Whole number	15
float	Number type that supports fractional values	1.25
str	Text inside quotation marks	"Hello" or "15"
bool	True/false value	True or False


In a script, type(a) calculates the type but does not display it by itself. print(type(a)) calculates and displays it.

Variable names are case-sensitive. They can contain letters, digits and underscores, but cannot start with a digit or be Python keywords. For example, student_name1 is valid; 1_student, student name and class are invalid.
4. Arithmetic operations
Using a = 15 and b = 12:
Expression	What it does	Result
a + b	Adds	27
a - b	Subtracts	3
a * b	Multiplies	180
a / b	Performs true division	1.25


I display each result using print(), for example print(a + b).

Other operators covered in revision:
Expression	Meaning	Result
5 / 2	True division	2.5
5 // 2	Floor division	2
15 % 12	Remainder	3
2 ** 3	Exponentiation: 2 to the power of 3	8


In Python 3, / produces a float for these integer inputs. The lecture slide showing 5 / 2 as 2 should instead use 5 // 2 for that result.
5. Type casting
Type casting means converting a value from one data type to another.
c = int(a / b)
print("c=", c)
print("type of c:", type(c))
Python first calculates 15 / 12 = 1.25. int() then removes the fractional part, so c becomes 1.
c= 1
type of c: <class 'int'>
Next I convert c into a float:
c = float(c)
print("new value of c:", c, "\nnew type of c:", type(c))
new value of c: 1.0
new type of c: <class 'float'>
int() truncates toward zero; it does not round to the nearest integer. For example, int(1.9) is 1. Converting 1 back to a float gives 1.0; it cannot recover the discarded .25.

\n starts a new line when used inside a string. Commas separate the values passed into print().
6. Strings and concatenation
message = "The result of a divided by b is?"
print(message + " " + str(c))
- message stores the text.
- + joins strings; this is called concatenation.
- " " adds a space.
- str(c) converts the float 1.0 into the string "1.0".
The result of a divided by b is? 1.0
This output shows the current, converted value of c. The original division result was 1.25.

A string is defined by quotation marks, not parentheses. Python cannot directly concatenate a string and a float with +; the number must first be converted to a string.

My screenshot also includes this extra conversion after displaying the message:
c = int(c)
print(c)
It changes c from 1.0 back to the integer 1 and prints 1.
7. Comparison operators
print("Is a greater than b?", a > b)
print("Is a equal to b?", a == b)
Is a greater than b? True
Is a equal to b? False
Since 15 is greater than 12, the first result is True. Since the values are different, the equality check returns False. Both results are Boolean values.
Operator	Meaning
=	Assign a value
==	Check equality
!=	Check inequality
> / <	Greater than / less than
>= / <=	Greater than or equal to / less than or equal to
and	Both conditions must be true
or	At least one condition must be true
not	Reverses a Boolean value


8. Complete worksheet example
This is a cleaned version of the code in my screenshot. Expected output is documented using comments, so Python does not try to execute it.
# Worksheet 1 — Session 2

# 1. Variables and types: both values are integers.
a = 15
b = 12
print(type(a))  # Expected: <class 'int'>
print(type(b))  # Expected: <class 'int'>

# 2. Arithmetic operations.
print(a + b)  # Expected: 27
print(a - b)  # Expected: 3
print(a * b)  # Expected: 180
print(a / b)  # Expected: 1.25

# 3. Convert the division result into an integer.
c = int(a / b)
print("c=", c)  # Expected: c= 1
print("type of c:", type(c))  # Expected: type of c: <class 'int'>

# Convert the integer into a float.
c = float(c)
print("new value of c:", c, "\nnew type of c:", type(c))
# Expected: new value of c: 1.0
# Expected on the next line: new type of c: <class 'float'>

# 4. Join a string with the converted value of c.
message = "The result of a divided by b is?"
print(message + " " + str(c))
# Expected: The result of a divided by b is? 1.0

# Extra practice from my screenshot: change c back into an integer.
c = int(c)
print(c)  # Expected: 1

# 5. Compare a and b.
print("Is a greater than b?", a > b)
# Expected: Is a greater than b? True
print("Is a equal to b?", a == b)
# Expected: Is a equal to b? False
Complete expected output:
<class 'int'>
<class 'int'>
27
3
180
1.25
c= 1
type of c: <class 'int'>
new value of c: 1.0
new type of c: <class 'float'>
The result of a divided by b is? 1.0
1
Is a greater than b? True
Is a equal to b? False
9. Running the worksheet on Windows
Save worksheet 1.py directly inside the project folder, alongside .venv. Keep my exercise files outside the environment folder.

Open the project in VS Code, save the file and use its terminal:
.\.venv\Scripts\python.exe ".\worksheet 1.py"
The first path selects the virtual environment's Python interpreter. The second path selects the script. The filename contains a space, so it is enclosed in quotation marks. This command can use the environment's interpreter even if the environment is not activated.
10. Errors I learned to fix
Problem	What I learned / fix
Python commands missing from VS Code	Trust my own project folder if it opens in Restricted Mode, check that the Microsoft Python extension is enabled and reload VS Code.
A folder accidentally named hello.py	Create a file, rather than a folder, directly inside the project.
No such file or directory	Check the saved filename, its location and the terminal's current folder.
A filename with spaces fails to run	Put the whole script path in quotation marks.
A PowerShell parser error after pasting	Cancel the unfinished input with Ctrl + C and enter one complete command once.
\n causes a syntax error	Put \n inside a quoted string.
Expected output causes SyntaxError	Remove it from the script or put # before it to make it a comment.
type(a) displays nothing	Use print(type(a)) in a script.
Changes do not appear when running	Save the file before running it again.


Comments start with # and explain the code without being executed. Actual output appears in the terminal.
11. Git and GitHub workflow
I configured my identity, created a local repository and linked it to:

Deep1421/ict105-week1
Command	Purpose
git config --global user.name "Deep Patel"	Set the author name for commits.
git config --global user.email "YOUR_GITHUB_EMAIL"	Set the commit email; replace the placeholder with my own email.
git init	Start a local Git repository.
git status	Check tracked, staged and untracked changes.
git add "worksheet 1.py"	Stage the worksheet for the next commit.
git commit -m "Complete Worksheet 1"	Save the staged changes as a local version.
git branch -M main	Name the current branch main.
git remote add origin https://github.com/Deep1421/ict105-week1.git	Connect the repository to GitHub once.
git push -u origin main	Upload the branch and set its upstream on the first push.
git push	Upload later commits using the saved upstream.


My .gitignore contains:
.venv/
__pycache__/
This keeps the virtual environment and generated Python cache files out of new commits. Source code, documentation and the worksheet screenshot can be tracked instead. Git identity configuration does not sign me into GitHub; authentication is a separate step.

To add this README and its screenshot after copying them into the project folder:
git add README.md assets/worksheet1-code.webp
git commit -m "Document Worksheet 1 learning and code"
git push
12. Lecture 1 and 2 revision notes
These concepts were covered in the lecture revision. Some extend beyond the worksheet exercises.
Concept	Easy explanation
Programming	Writing instructions for a computer to perform tasks.
Syntax	The rules for correctly structured code.
Semantics	The meaning of the instructions.
Algorithm	A step-by-step way to solve a problem.
Interpreter	Executes a program; Python uses an interpreter to run these scripts.
Compiler	Translates source code into another form, such as machine code.
Debugger	Helps inspect code and investigate errors.
Development tools	Editors, IDEs, compilers/interpreters and debuggers support development.
Language uses	Python supports automation, web development, data analysis and AI; Java is common in enterprise applications; C++ supports performance-sensitive software. Scripting is also a form of programming.
Source control	Records changes for history, collaboration and recovery. Git and Mercurial are distributed systems; SVN is centralised.
Development pipeline	A sequence of building, testing and deploying software.
Continuous Integration (CI)	Frequently integrate changes and run automated checks to catch problems early. Jenkins, Travis CI and CircleCI are examples of CI tools.
Continuous Delivery (CD)	Keep tested software ready for a reliable release; a production release can still require approval.
Continuous deployment	Automatically release passing changes to production.
Code quality	Use readable names, simple code, reviews and refactoring; keep learning and engage with the developer community.
Indentation	Defines code blocks in Python. if, else and function definitions also need the appropriate colon.
Local variable	A variable assigned inside a function is normally local to that function. Ordinary if and for blocks do not create a new local scope.
Global variable	A module-level variable; use global inside a function when reassigning that module-level name. Limit globals to reduce unexpected changes.
String slicing	"Hello World"[0:5] gives "Hello"; the end position is excluded.
String methods	"Hello".upper() gives "HELLO"; .lower() gives "hello"; len("Hello") gives 5.
f-string	f"Hello, {name}" inserts the value of name into text.
Augmented assignment	x += 2 means x = x + 2.
Floating-point precision	0.1 + 0.2 can produce 0.30000000000000004; round(0.1 + 0.2, 2) gives 0.3.


13. What I can now explain
- How Python, VS Code, a virtual environment, Git and GitHub fit together.
- How to create, save and run a Python file.
- How to store values, check their types and perform calculations.
- How int(), float() and str() convert values.
- How to join strings and display text on separate lines.
- How comparisons produce Boolean results.
- How to distinguish executable code, comments and expected output.
- How to stage, commit and upload code changes.
The main lesson from this worksheet is to write a small section, predict its output, save it, run it and compare the actual result with the prediction.
