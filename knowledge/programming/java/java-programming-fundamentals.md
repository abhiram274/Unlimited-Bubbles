
\# Java Programming Fundamentals

> Java is a widely used, object-oriented programming language. This guide introduces the core concepts of Java, from writing your first program to working with variables, loops, arrays, and methods.

\## What is Java?

Java is a high-level, general-purpose programming language developed by Sun Microsystems and released in 1995. It is now maintained by Oracle and the Java community.

Java is commonly used for:

\- Backend and server-side applications.

\- Enterprise software.

\- Android development.

\- Desktop applications.

\- Cloud-based applications.

\### Key features of Java

\- \*\*Platform independent:\*\* Java source code is compiled into bytecode, which can run on any compatible Java Virtual Machine (JVM).

\- \*\*Object-oriented:\*\* Java organizes programs using classes and objects.

\- \*\*Strongly typed:\*\* Variables have declared types, and the compiler checks type compatibility.

\- \*\*Automatic memory management:\*\* Java uses garbage collection to manage objects that are no longer reachable.

\- \*\*Multithreading support:\*\* Java provides tools for running multiple tasks concurrently.

\- \*\*Rich standard library:\*\* Java includes built-in APIs for collections, networking, file handling, and more.

\## JDK, JRE, and JVM

These three terms describe important parts of the Java platform.

\### JVM (Java Virtual Machine)

The JVM is the runtime environment that executes Java bytecode. It allows the same compiled Java program to run on different operating systems, provided a compatible JVM is available.

\### JRE (Java Runtime Environment)

The JRE provides the components required to run Java applications, including the JVM and supporting runtime libraries.

\### JDK (Java Development Kit)

The JDK provides tools for developing Java applications. It includes the compiler (`javac`), runtime components, and other development utilities.

\### Difference between JDK, JRE, and JVM

| Component | Main purpose |

|---|---|

| JVM | Executes Java bytecode |

| JRE | Provides the environment to run Java applications |

| JDK | Provides tools to develop and run Java applications |

\*\*Remember:\*\* You need the JDK to compile Java source code.

\## Variables and Data Types

A variable is a named storage location used to hold a value during program execution.

\### Declaring variables

The general syntax is:

```java

dataType variableName = value;

```

Example:

```java

public class Main {

&#x20;   public static void main(String\[] args) {

&#x20;       int age = 20;

&#x20;       String name = "Alex";

&#x20;       double height = 5.8;

&#x20;       boolean isStudent = true;



&#x20;       System.out.println(name);

&#x20;       System.out.println(age);

&#x20;       System.out.println(height);

&#x20;       System.out.println(isStudent);

&#x20;   }

}

```

\### Primitive data types

Java has eight primitive data types.

| Data type | Description | Example |

|---|---|---|

| byte | Small integer | `byte n = 10;` |

| short | Short integer | `short n = 1000;` |

| int | Integer | `int age = 20;` |

| long | Large integer | `long population = 8000000L;` |

| float | Single-precision decimal | `float price = 10.5f;` |

| double | Double-precision decimal | `double pi = 3.14159;` |

| char | Single character | `char grade = 'A';` |

| boolean | True or false | `boolean active = true;` |

Java also has reference types, such as `String`, arrays, and objects. A reference variable stores a reference to an object rather than the object's primitive value.

\## Operators and Control Statements

Operators are symbols used to perform operations on values and variables.

\### Types of operators

| Operator type | Operators | Purpose |

|---|---|---|

| Arithmetic | `+`, `-`, `\*`, `/`, `%` | Mathematical operations |

| Relational | `==`, `!=`, `>`, `<`, `>=`, `<=` | Compare values |

| Logical | `\&\&`, `||`, `!` | Combine or reverse conditions |

| Assignment | `=`, `+=`, `-=`, `\*=` | Assign or update values |

| Unary | `++`, `--` | Increment or decrement a value |

Example:

```java

public class Main {

&#x20;   public static void main(String\[] args) {

&#x20;       int a = 10;

&#x20;       int b = 5;



&#x20;       System.out.println(a + b);

&#x20;       System.out.println(a > b);

&#x20;       System.out.println(a != b);

&#x20;   }

}

```

\### Conditional statements

Conditional statements allow a program to make decisions.

\*\*if-else statement:\*\*

```java

public class Main {

&#x20;   public static void main(String\[] args) {

&#x20;       int age = 18;



&#x20;       if (age >= 18) {

&#x20;           System.out.println("Eligible to vote");

&#x20;       } else {

&#x20;           System.out.println("Not eligible to vote");

&#x20;       }

&#x20;   }

}

```

\*\*switch statement:\*\*

A `switch` statement selects a matching branch based on an expression.

```java

public class Main {

&#x20;   public static void main(String\[] args) {

&#x20;       int day = 2;



&#x20;       switch (day) {

&#x20;           case 1:

&#x20;               System.out.println("Monday");

&#x20;               break;

&#x20;           case 2:

&#x20;               System.out.println("Tuesday");

&#x20;               break;

&#x20;           default:

&#x20;               System.out.println("Other day");

&#x20;       }

&#x20;   }

}

```

The `break` statement prevents execution from continuing into the following cases.

\## Loops and Arrays

\### Loops

Loops execute a block of code repeatedly while a condition is satisfied or while elements remain to be processed.

\*\*for loop:\*\*

Useful when the number of iterations is known.

```java

public class Main {

&#x20;   public static void main(String\[] args) {

&#x20;       for (int i = 1; i <= 5; i++) {

&#x20;           System.out.println(i);

&#x20;       }

&#x20;   }

}

```

\*\*while loop:\*\*

Checks the condition before each iteration.

```java

public class Main {

&#x20;   public static void main(String\[] args) {

&#x20;       int i = 1;



&#x20;       while (i <= 5) {

&#x20;           System.out.println(i);

&#x20;           i++;

&#x20;       }

&#x20;   }

}

```

\*\*do-while loop:\*\*

Executes the body at least once because the condition is checked after the body.

```java

public class Main {

&#x20;   public static void main(String\[] args) {

&#x20;       int i = 1;



&#x20;       do {

&#x20;           System.out.println(i);

&#x20;           i++;

&#x20;       } while (i <= 5);

&#x20;   }

}

```

\### Arrays

An array stores a fixed number of values of the same type. Array indexing starts at zero.

Example:

```java

public class Main {

&#x20;   public static void main(String\[] args) {

&#x20;       int\[] marks = {85, 90, 78, 92};



&#x20;       System.out.println(marks\[0]);



&#x20;       for (int mark : marks) {

&#x20;           System.out.println(mark);

&#x20;       }

&#x20;   }

}

```

The `marks.length` property gives the number of elements in the array.

Example:

```java

int\[] numbers = {10, 20, 30};



System.out.println(numbers.length);

```

Arrays have a fixed length after creation. Use collections such as `ArrayList` when a resizable collection is needed.

\## Methods and Basic Examples

A method is a named block of code that performs a particular task. Methods help organize code, reduce repetition, and make programs easier to maintain.

\### Method syntax

```java

returnType methodName(parameters) {

&#x20;   // statements

&#x20;   return value;

}

```

Example:

```java

public class Main {



&#x20;   static int add(int a, int b) {

&#x20;       return a + b;

&#x20;   }



&#x20;   public static void main(String\[] args) {

&#x20;       int result = add(10, 20);

&#x20;       System.out.println(result);

&#x20;   }

}

```

\*\*Explanation:\*\*

\- `static` allows the method to be called without creating an object of the class.

\- `int` is the return type.

\- `add` is the method name.

\- `a` and `b` are parameters.

\- `return` sends the calculated result back to the caller.

A method with no return value uses the `void` keyword.

\## Common Beginner Mistakes

Beginners may encounter the following errors when learning Java:

1\. \*\*Missing semicolons:\*\* Most Java statements must end with a semicolon (`;`).

2\. \*\*Incorrect capitalization:\*\* Java is case-sensitive. `Main` and `main` are different identifiers.

3\. \*\*Using `=` instead of `==`:\*\* `=` assigns a value, while `==` compares values.

4\. \*\*Incorrect array indexing:\*\* Accessing an index outside the valid range causes an `ArrayIndexOutOfBoundsException`.

5\. \*\*Infinite loops:\*\* Forgetting to update a loop variable may cause a loop to run indefinitely.

6\. \*\*Type mismatch:\*\* Assigning an incompatible value to a variable causes a compilation error.

7\. \*\*Confusing `==` and `.equals()`:\*\* For comparing the contents of strings, use `.equals()` rather than relying on `==`.

8\. \*\*Ignoring error messages:\*\* Compiler errors often identify the file and line where a problem occurs. Read them carefully instead of changing code randomly.

Example of correct string comparison:

```java

public class Main {

&#x20;   public static void main(String\[] args) {

&#x20;       String first = "Java";

&#x20;       String second = "Java";



&#x20;       if (first.equals(second)) {

&#x20;           System.out.println("Strings are equal");

&#x20;       }

&#x20;   }

}

```

\## Further Learning

The following official resources provide additional explanations and examples:

\- \[Dev.java - Learn Java](<https://dev.java/learn/>)

\- \[Oracle Java Tutorials](<https://docs.oracle.com/javase/tutorial/>)

\- \[Oracle Java Documentation](<https://docs.oracle.com/en/java/javase/>)

\## Metadata

\- \*\*Category:\*\* Programming

\- \*\*Audience:\*\* Beginner

\- \*\*Relevant language or technology:\*\* Java

\- \*\*Version/context:\*\* Core Java fundamentals

\- \*\*Last checked:\*\* 2026-12-20
