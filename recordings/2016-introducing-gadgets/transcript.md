# Introducing Gadgets

How many of you have heard of Shiny gadgets before? Oh, wow, practically everyone. Okay. So then you already know that there are three main differences between a Shiny gadget and a Shiny app.

The first one is kind of the why. So Shiny apps you normally use for communicating with other people, whereas Shiny gadgets, you're typically going to be programming with them. Shiny apps are aimed at decision makers. Shiny gadgets are aimed at people like you, data scientists and data analysts.

And finally, Shiny apps, you typically deploy them somewhere. You might prototype them on your local computer, but eventually you deploy them to run on a server somewhere else, whereas gadgets, you invoke them like a function.

So there are basically three main differences between a Shiny app and a Shiny gadget. So first of all, you call a Shiny gadget exactly like a function call. So a function is going to create the Shiny gadget for you.

Then rather than using the UI tools built into Shiny, you will typically use the UI tools built into this miniUI package because your gadget is going to display inside of RStudio. So it's going to display in a fairly constrained space, so we're going to use some slightly different defaults to make sure everything fits in.

And then finally, a gadget, as Winston mentioned earlier, is always going to return a value. You're going to call `stopApp`, your app is going to finish, and it's going to return a value to the user.

So here's the simplest useful gadget. I'm just going to run this code in RStudio. So I run this code. It says, “Please enter your password.” I'm going to enter my password. I click Done, and now you all know my password.

So this is actually useful. Actually, this is the simplest possible useful gadget. You can see it's very simple, right? You've seen UI before, you've seen server before, you've seen `runApp` before. `runGadget` is very, very similar to `runApp`. It just sets a few defaults very slightly differently.

What's useful about this widget is when you want people to enter their password for things, maybe you need to connect to a web service or connect to a database, it's really nice if they don't enter their password into the console because that's going to end up in their R history and potentially be saved and easy for people to find.

So the main things that are different here between a regular Shiny app and a Shiny gadget is first of all, we use these functions from miniUI, right? So we use a `miniPage`, we use a `gadgetTitleBar`, and we use a `miniContentPanel`. These widgets are designed for small spaces. They take up as much space as possible. We'll talk more about each of these things in turn.

Then we're going to use `stopApp`. So `stopApp` stops the app, and then the first argument to `stopApp` is going to be the value that the app is going to return. So the value that this get password function is going to return, right? So it's just returning the password field that I created up here with a regular Shiny control.

And then finally, the way we create a gadget, we always wrap a gadget up into a function. This function doesn't have any arguments, but we'll make our gadgets more complicated very shortly. And so we invoke this gadget by calling that function.

So let's switch to a slightly more complicated example, kind of building off what Winston just showed you. So this is a little brushing example. I made it a little bit more complicated than Winston's.

So you can select points. You can say thumbs down, I don't want those in my sample. Or you can select some points and say thumbs up, I do want them in my sample. Or I could say don't select any points or select all the points.

Now hopefully the use of this is fairly obvious. You know, you've got that one weird point that you want to find out more information about, but selecting that point with code is really hard. There are a lot of operations that you can do very easily kind of visually with direct manipulation that are very hard to do with code. But the neat thing about this is we can do the manipulation visually, directly, and then we can get the results as code.

Although here I forgot to save the results, so I just threw it away. So let's not do that. So now I have this vector which gives me just a logical vector giving me which points I selected. Now I can feed this into other steps in my analysis. I can find out what's special about those points, why they're weird in this plot.

So we use some more functions from the miniUI package. So the gadget title bar, let's explain this in a bit more detail. So basically, instead of saying `shinyPage`, `fluidPage`, we say `miniPage`. That gives us a page that's going to fill up all of the available space.

We say `gadgetTitleBar`. That is going to create this title bar. So every gadget has basically a Cancel, or a way to exit, and a Done to say, hey, I'm done using this gadget, now go on, by default.

And we have a `miniContentPanel`. So everything in miniUI is designed to stretch to fill up all the space. You're also going to have lots of other components that are not designed to stretch and fill up all the space by default. And the mini content block is kind of a way to get these into this miniUI stretchy framework.

So here I'm just going to put a plot in it and I'm going to say fill up all of the available space, take up 100% of the height and 100% of the width by default. And so I get this. Let's just quickly take a look at that, actually. So you can see that as I resize this pane, the plot always takes up all of the available space, right?

Because we're in this very constrained, this very small environment, we want our controls to take up as much space as possible. This is very different to the regular Shiny app. If you imagine someone using an app in a browser, there's much, much, much more space than one little pane in RStudio.

And then finally down the bottom, we use this button block, which I've got four regular Shiny action buttons in. So miniUI does not provide every single component that you might need. It just provides the main kind of stretchy pieces you're going to use to create a gadget. You then fill it out with all of the usual Shiny controls that you're already familiar with.

So again, we have the `miniPage`, that's the whole thing. We have this mini title bar. So `gadgetTitleBar` creates a mini title bar with a Cancel button and a Done button. We have this `miniContentPanel` which lets us translate kind of, well, particularly plots, I think, to fill up as much space as possible, and then this `miniButtonBlock`.

The other thing that we have is a `miniTabstripPanel`. I think that's the only other function in the miniUI package. The miniUI package is very mini. You also get this `miniTabstripPanel` which visually is very similar to this but lets you choose basically different tabs up above.

Now the other thing that this example needs, and as Winston just showed you, we need some way to kind of track state over time. And this is where the combination of reactive values and observers is really important. And if Joe had had time to finish his tutorial this morning, he would have clearly explained as to why it's okay to do reactive values and observers here, but why you should never normally do it.

But basically it's because we want to keep track of the state that's changing over time. We no longer have a tree, we have kind of a graph where one of our outputs needs to feed back into one of our reactives.

But so we're going to generate this with the `reactiveValues` function. I'm just going to put a vector there that is going to be `TRUE`. So I'm going to start with everything selected. I have one `TRUE` for each row in the data.

And then I'm just going to display that using ggplot. There's one little trick here to make my life a little easier: I actually display all of the points and then I plot on top of those the excluded points and color them gray to make them less visually obvious.

So we have those reactive values, then we're going to use `observeEvent`. So first of all, what I did, well, this is kind of the second thing I did. Initially I had this `brushedPoints` data. This just gets that Boolean vector.

Initially I had copied and pasted it in multiple places. I realized that I was duplicating code. So much like when you recognize you're duplicating code in a regular R function and you'd extract that out into its own function, the equivalent of that when you're inside a Shiny app is pulling it out into a reactive.

So this just gives me a Boolean vector of which points are currently under the brush and which are not. And then I basically have four events. So I'm either going to add it, in which case it's already there or I've just selected it. I'm going to remove it or subtract it, which I do not remember why this Boolean expression works, but it does work.

And I can tell you the way I figured that out is basically through some guess that it needed to have an AND and a NOT somewhere, and through trial and error. And then I have two others that basically reset the state: one that replaces all of the values with `TRUE`s and one that replaces them all with `FALSE`s.

So this is a really powerful pattern for when you want to kind of maintain state over time. You create this `reactiveValues` and then you use `observeEvent` to update it over time. So that is basically gadgets.

Shiny gadgets, I think, are incredibly, incredibly simple. The main idea is that you can use a function to generate a Shiny app. That function can have arguments, so you're not really just generating a single app, but you're generating a family of apps. They're going to be different depending on the arguments to that function.

Gadgets are designed to be embedded inside RStudio, so you generally design the UI slightly differently so it fills up all of the available space. But that's really all there is to a gadget.

A neat application of gadgets is as an add-in to RStudio. So RStudio add-ins basically allow you to call arbitrary R code. So I'm going to show you this.

My package that has some RStudio add-ins in it is called `hadaddin`. So I've written a little add-in here that translates text. So here I'm going to translate it into Arabic. It's disappeared. And Torif, can you verify the accuracy of that translation?

It's Arabic. So you'll see I get a menu item. This is basically another way of displaying a Shiny gadget. I'll explain how you get this display instead of the display in the panel very shortly.

The other thing to notice—does anyone speak Catalan here? That's impressive. So not only do we get that Shiny app inside of RStudio, it actually replaces the text in the console. And it does this using the—this is again nothing special, this is just calling R code in the `rstudioapi` package, which lets you control RStudio with R code.

So the main difference here is when I called `runGadget`, I specified the viewer to use this dialog viewer, which gives a modal dialog, so that pops in front of everything else in RStudio and you can't do anything in RStudio until this has been resolved.

Now when debugging this, I discovered one thing that you should never do in a dialog box, and that is to put a browser in there, because then you end up with a modal dialog box and you can't get into the browser. But hopefully the RStudio IDE team will fix that, which of course I'm looking at them pointedly.

Okay. So to create an add-in, basically all you have to do is write some code. That code is obviously going to have some dependencies, and the best way in R to bundle up code and dependencies is in a package. So you'll need to make a package and then you need to add in an `inst/rstudio/addins.dcf` file that basically just lists the add-ins: what's the name, what does it do, what function should you call, and is it interactive.

So there are two types of add-ins. I didn't show you the other type of add-in, but that just calls arbitrary code; it doesn't open up any kind of widget. So basically add-ins allow you, if there's something that RStudio does not already do that you want to do, you can now make your own UI using Shiny, you can modify the state of RStudio using the `rstudioapi` package.

So this talk is probably way too short, which is good because I don't think there's much that—it's the idea of the gadget that is powerful, the idea that you can use a Shiny app to collect information from the user. I want to show off one other little app that I made during Joe's tutorial this morning.

So the idea of this app, I think it's a really common problem: when you're doing data analysis, often you want to kind of quickly iterate to get to the right point. The first time you do a filter, you always do the wrong filter. So the faster you can do lots and lots of wrong filters, the more quickly you'll get to the right filter.

So what this widget does is basically allows you to write a filter statement that works with dplyr `filter` in particular, so you can quickly iterate here to find exactly those rows that you're interested in. And then when you click done, I haven't quite piped all the pieces together, but basically what this gadget does is prints out the code that you would need to run to simulate what you just did interactively.

So I think the thing that's to me really, really interesting about this combination of gadgets and add-ins is that it allows you to solve problems that are hard to express with code, but you want to be able to do them reproducibly. This allows you to kind of narrow in exactly what you want to do and then capture that in code so that you have that record of what did I do interactively.

So I think there's lots and lots of other things you could do with this. I think color picking is a really obvious choice. Like it would be nice to be able to use a proper color picker rather than randomly changing characters in the hex code. You might want to build plots interactively or, as I've shown you, you might also want to select points.

So just to finish up and while I take questions, I wanted to leave this on the screen. These are the three key components of a gadget. You write a function. There is an article about gadgets here. You use the miniUI package to create a user interface that's tailored to small spaces. There's an article about that here. And then finally, your app returns a value using `stopApp`.

And before I finish talking, I should point out that I have absolutely no involvement in writing any of this code. I did not know anything about gadgets until I gave this talk, and the reason I wanted to give this talk was I thought gadgets seemed really cool and I wanted to learn about them, and indeed they are pretty cool. Thank you.
