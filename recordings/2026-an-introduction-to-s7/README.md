# An introduction to S7

R has two object systems, S3 and S4. S7 is designed to succeed them both. It was designed collaboratively with members from R-Core, Bioconductor, and Posit, and it's used in one of R's most popular packages.

![The slide identifies ggplot2 as a package built on S7 since ggplot2 4.0.0.](images/00014.jpg)

S7 in production

Start with a class, a formal definition with typed properties. Call the class to make an object, then use `@` to get and set properties. Properties are type-checked, so assigning the wrong type is an error.

![The code defines Dog with a character name property and a numeric age property. An outline drawing of a dog illustrates the class as a definition without data.](images/00018.jpg)

Defining a Dog class

![The code creates a Dog named Lola with age 11, then uses @ to change her age to 12. A colored dog illustration represents the object.](images/00023.jpg)

Creating and updating an object

![Assigning the text "twelve" to Lola's age produces an error: age must be an integer or double, not a character.](images/00029.jpg)

Property validation

Generics are functions with a different method for each class. Lola says woof. Fluffy says meow. Classes can share a parent. Write one method for pet, and every pet gets it.

![The speak generic has separate methods for Dog and Cat, returning "Woof" and "Meow" respectively.](images/00033.jpg)

Defining methods for a generic

![speak(lola) returns "Woof", while speak(fluffy) returns "Meow".](images/00037.jpg)

Calling the speak generic

![A diagram shows Dog and Cat inheriting from Pet. A describe method for Pet lets describe(lola) return "Lola is 11 years old".](images/00042.jpg)

Inheritance from a shared parent

Compared to S3, you gain formal classes and validation, and S7 objects are still S3 objects. Compared to S4, you get single inheritance, simpler dispatch, and no break from S3.

![The slide contrasts an S3 class label with an S7 class definition. class(lola) returns both "Dog" and "S7_object".](images/00049.jpg)

S7 compared with S3

![The slide replaces crossed-out S4 features—multiple inheritance, distance-based dispatch, and a clean break from S3—with single inheritance, simple dispatch, and compatibility with S3.](images/00055.jpg)

S7 compared with S4

Install S7 from CRAN and start with the S7 basics article.

![The slide shows the command install.packages("S7") and directs viewers to the S7 basics article at rconsortium.github.io/S7.](images/00060.jpg)

Getting started with S7
