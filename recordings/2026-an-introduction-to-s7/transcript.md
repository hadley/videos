# An introduction to S7

R has two object systems, S3 and S4. S7 is designed to succeed them both. It was designed collaboratively with members from R-Core, Bioconductor, and Posit, and it's used in one of R's most popular packages.

Start with a class, a formal definition with typed properties. Call the class to make an object, then use `@` to get and set properties. Properties are type-checked, so assigning the wrong type is an error.

Generics are functions with a different method for each class. Lola says woof. Fluffy says meow. Classes can share a parent. Write one method for pet, and every pet gets it.

Compared to S3, you gain formal classes and validation, and S7 objects are still S3 objects. Compared to S4, you get single inheritance, simpler dispatch, and no break from S3.

Install S7 from CRAN and start with the S7 basics article.
