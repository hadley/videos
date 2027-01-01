# Project workflow

Hi there. Today I wanted to share with you some tips about my RStudio project workflow. You won't normally see me use these techniques because most of the time I have the project already open when I give a presentation, but I use these techniques again and again and again throughout the day, and they save me a bunch of time.

I developed these because a couple of years ago I noticed that most of the files that I opened were either Keynote files or RStudio projects, and it was worth tweaking my workflow to figure out how to open these files as efficiently as possible.

The way I open these files is with Alfred. Alfred is a file launcher, a general productivity tool. It's available only for the Mac, but there are plenty of other options available for other operating systems.

To use a program like Alfred, you press a keyboard shortcut—mine is Control+Space—and it's going to pop up a launcher. A launcher is much like a command line: it sits there with a blinking cursor staring at you, but you can type a few letters. Here I'm typing tidyr, press Enter, and that's going to open up the tidyr project.

![The query “tidyr” returns tidyr.Rproj as the highlighted first result, above a Keynote file.](images/00062.jpg)

Finding the tidyr project with Alfred.

Again, if I want to open dplyr, for example, I type the first few letters. It doesn't matter where this file lives; press Enter, and that's going to pop open.

![Over the open tidyr project in RStudio, Alfred shows results for “dply,” with dplyr.Rproj highlighted at the top.](images/00074.jpg)

Searching for the dplyr project.

Then when I've got a bunch of projects open, let's open Advanced R. That's something else I'm working on at the moment. When I open that, if I'm toggling between projects, I'm going to use Command+Tab to quickly navigate between these projects.

How did I set this up? If I open up Alfred again and I use the keyboard shortcut to open up the preferences pane, there's this advanced pane. I've dragged in Keynote presentations and RStudio projects, which unfortunately have not a great name currently, and that means that Alfred will automatically index all of those files regardless of where they live on my computer.

![The preferences window shows file-search options and a search-scope list. The pointer is over the Advanced button for additional file types.](images/00109.jpg)

Alfred’s default results preferences.

![In Alfred Preferences, the file-type list contains a Keynote Presentation entry and a second entry shown as a long identifier. The dialog says files can be dropped in to add their types to the default results.](images/00135.jpg)

Alfred’s user-defined file types

Maybe this workflow is only a small improvement over your existing workflow of opening files, but I think for something like this that you're doing again and again and again and again throughout the day, it can be worth investing even if the payoff individually is so small, because you're going to do this so many times.
