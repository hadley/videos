# A minimal reprex for a shiny app

One of the things I talk about a lot is how important it is to create a reprex if you want to get help, or a minimal reprex that includes as little code as possible. Since a lot of people seem to struggle with this, I thought I'd do a quick demo of how I take a reprex that someone has provided and turn it into a minimal reprex to make it as small as possible.

This isn't something that I just ask people to do because I like asking for it. This is genuinely the thing that I do first when I try and solve any problem with my own code.

So I'm going to show you an example from an RStudio Community question about Shiny. I don't want to pick on the person who asked that at all, but this is a great example of an app that's got a problem. And to try and help solve that problem, there's about 150 lines of code. And so if I'm going to help someone with this problem, the first thing I'm going to do is try and reduce this down to be as small as possible.

So the first thing I do is try to go through, make sure I have all the packages. Let's install that. I don't have kableExtra, so let's install that. tidyverse, DT, and I need to install shinyWidgets.

Okay, now I can create this function, the UI, create the server, and run the app. And let's see, I'm using the conflicted package, and it's identified a conflict, so I'm just going to resolve that conflict. I want to use the `renderDataTable` function from the DT package.

We still have `confirmSweetAlert`. Check I load all these packages, and run this again. Okay. So I don't really know what's going on here, and the reset button doesn't do anything, but let's proceed anyway with my attempt to make this a little simpler so I can understand what's going on.

So the first thing I do is I'm just going to restyle this code so it's easy for me to read. I use the styler package for this, which I've just bound to a keyboard shortcut in RStudio. That gets me a little bit of a nicer place to start.

And so we can see we've got this big function, `function.cl`. Guessing from the context, that's something to do with clustering, so we'll just kind of put that aside right now. There's a lot going on in that function, but we can see it returns two things, something that is industry exclusion and data table one.

So maybe we could just run this `function.cl`. How do we run that? Takes a data frame. How's it used down here? The `df`, but I think this `df` actually needs to be hoisted up here. So we've got some sample data, and then I can call it with—okay.

And so I get an industry and the data, and now that I made that change, let's see if that app works now. Still doesn't do anything. So let's keep working. So let's reduce the UI a little bit.

Well, this title panel doesn't do anything. This is really simple, so I don't really need any extra layouts. I'm just going to rip all that out just to make my UI as simple as possible.

Okay, so what do we do? Well, we're calling this with a reactive. So what is going on here? Well, this doesn't need to be reactive since it's just called with all constants. So that means we can remove the parentheses around that, and that's got a bunch of extra ones.

Okay, let's call this industry. Let's call this excluded, actually, and let's call this data. And we don't actually need those, and I need this return, so let's get rid of that. Actually, I will save it.

Okay. It's complaining that I haven't supplied a `k`. Looks like it's being defaulted to four down there, so let's just delete that. Okay, now let's move that to the top.

And we've got output end, that doesn't exist here, but that's just going to be a table of the industries. But I think when we ran this before, it's just going to be a number, so let's just put a text and text output here. Call it excluded.

And so output excluded. And this is just for debugging, so I'm going to use `renderPrint`, `model.cl`, `model.cl`. So I want to re-execute this function so I get my new names. Excluded. Okay. And we'll leave that there for now.

Now we've got some big observe block here. Let's confirm status. So that looks like it just gets set once. So I'm just going to simplify this and just add another action button called confirm.

And so we'll just observe event input confirm. So that'll come up every time I click that button. And then let's just get rid of all the conditioning in there so this is always going to work.

And then I think I can get rid of this confirmed status, which I'm hoping, just kind of guessing, isn't actually important. So remove that, and then I think that means we can remove this reset button as well. And let's see, why am I getting a syntax error there?

Okay, so let's run this again. Okay, and this is great. Now I actually have some output, which is great. And then if I click confirm, so it's excluding industry five.

Okay, well, that's all very well and good, but what do we actually want to do with this? So what's going on here? There's no point requiring that since it's not reactive. And so that is just this.

Data table there. We don't need this explicit return. Data table one. Okay, same as before. Let's get rid of these options because they don't seem to be relevant either.

Okay. So now we've got the data table. Okay, so now we can actually go back. We're not using plot here. Are we actually using kableExtra?

We're using the tidyverse. Let's just restart R, reload that. We're using that that is empty. So we just say if length is greater than zero—oops, equals, what was that? If it's not empty. So if the length is greater than zero.

Okay, that looks like the only use of the tidyverse there. Can remove artist, restart R, rerun that. Looks like we don't need artist. What about geosphere? Let's restart that again just to be sure. Okay, we do need geosphere. Restart R, delete kableExtra.

Okay. And then I think we can actually get rid of DT because there's a data table built into Shiny. And in fact, I mean, that's not even really related to the thing, so we could call it data table. Let's data table output. Restart R again, just check that that is okay.

Now, where is the data table coming from? I think now. Okay, again, closer, and actually we don't even really need a data table there. We could just call it table output and render table. Why add complexity to a reprex when we don't need it?

Okay, we're getting closer. And in fact, we should keep these the same, I guess. Okay. So we've got a lot simpler.

Let's see if we can simplify `confirmSweetAlert`. Let's eliminate all of these arguments. Text. We don't really need to do this. Excluding cluster. Simplify that just because the styling doesn't matter. Do we have to supply a type? Sounds like it really is a question. And we don't really need to even.

Okay, and we should change this to excluded as well just so we can actually tell what's happening. And then let's call this cluster. We won't use random capital letters because it's hard to type. Let's call it clustering just to make it a little more. Run the whole thing again.

Okay, and so the original question was the output table is generated with industry five excluded, but don't want to. So there's no current way to—how do we choose which ones are excluded? So let's see what's going on inside this function.

So it seems like the problem is that the exclusion is actually happening in this function, so let's just pull that out. Okay, now it's the—okay. So now we need somewhere to actually do the exclusion.

So probably it's a little easier, rather than doing this in a dialog box, just to understand what the flow is, to start with a select input. We'll call that exclude industries. Yes or no.

Okay, so now we'll do this cluster data. We want a reactive: if input exclude equals yes, we want to exclude it. Otherwise, we want the data to just be—we might as well pull this out. And we might as well order it here, and then we can simplify that even further. And then we're getting rid of this input confirm.

Okay, so if it's excluded, let's just put a browser statement there so I can see what I'm playing with. Okay, so we want to exclude it. Data looks like this. I think industries is a list column. Oh, yeah, it's a list column. Oh no, it's not a list column. It's all pasted together.

How did that happen? I wonder if we can find that. We can't find that. Don't really know what's going on here. So I'm just going to hack my way around the problem, and we'll just split these apart.

Cluster, we'll do data industries. We'll split by that. Oops, cluster. We'll call that clusters. We'll call that industries, actually.

And then we just want to find—just do like a `sapply`. We just do something quick and dirty. Industries function. Each industry, is clustering excluded in that? That's not what I wanted. Industries.

Oh, I need to make this numeric. Again, this is just—oops, an `x`. Okay, so I'm just doing a bunch of code here because I don't understand how this function up here works. We'd much better fix this higher up, but since I don't understand that, I'm just going to hack my way around it, and we will exclude those.

We better call those `keep`. Better call it `drop`. We want all the rows except the ones we've dropped. Check that, and there we go. That looks good.

So I'm going to quit that, quit the browser, restart the app. `industries` not found. Oops, I accidentally deleted too much before. `industries`, `data`, `industry`. Non-character argument.

Well, I'm clearly messing something up, so let's put my browser back in, rerun the whole thing. This line work? Nope. `Data`. Of course, it's a capital letter at the start.

Okay, that looks better. Run that again. And now we can choose whether or not to include the industries. So let's go ahead and delete this.

Well, I've kind of solved the problem in passing, but a nice little app that, if I was still struggling with, I could still share with someone else. If I was going to share this, if I'd written this code, I'd also go through and make this as simple as possible, because in this case, it actually turned out the problem really was inside this function because it wasn't giving us enough control to do what we wanted in the app.

So I'm going to leave it there. Hopefully, you got something from that. Pretty standard process I follow when I am creating a reprex for someone or myself.
