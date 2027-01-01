# A minimal reprex for a shiny app

One of the things I talk about a lot is how important it is to create a reprex if you want to get help, or a minimal reprex that includes as little code as possible. Since a lot of people seem to struggle with this, I thought I'd do a quick demo of how I take a reprex that someone has provided and turn it into a minimal reprex to make it as small as possible.

This isn't something that I ask people to do because I like asking for it. This is genuinely the thing that I do first when I try and solve any problem with my own code.

I'm going to show you an example from an RStudio Community question about Shiny. I don't want to pick on the person who asked that at all, but this is a great example of an app that's got a problem. To try and help solve that problem, there's about 150 lines of code. If I'm going to help someone with this problem, the first thing I'm going to do is try and reduce this down to be as small as possible.

![The editor is near the end of the roughly 150-line script, showing code for a data table, a reset observer, and the call to run the app.](images/00049.jpg)

The original Shiny app code in RStudio.

The first thing I do is try to go through, make sure I have all the packages. Let's install that. I don't have kableExtra, so let's install that. tidyverse, DT, and I need to install shinyWidgets.

![The script lists several libraries. The console reports that the rdist package is not installed, and an install.packages command is being entered.](images/00069.jpg)

Checking the app’s package dependencies.

Now I can create this function, the UI, create the server, and run the app. Let's see, I'm using the conflicted package, and it's identified a conflict, so I'm going to resolve that conflict. I want to use the `renderDataTable` function from the DT package.

We still have `confirmSweetAlert`. Check I load all these packages, and run this again. I don't know what's going on here, and the reset button doesn't do anything, but let's proceed anyway with my attempt to make this a little simpler so I can understand what's going on.

![After the app starts listening locally, the console reports that it could not find confirmSweetAlert. The editor shows the reset observer and data-table code.](images/00139.jpg)

The app encounters a missing function.

![The alert says industry 5 is being excluded from clustering and offers “Not yet” and “Confirm” buttons. A Reset button appears above it.](images/00161.jpg)

The clustering app displays an alert.

The first thing I do is I'm going to restyle this code so it's easy for me to read. I use the styler package for this, which I've bound to a keyboard shortcut in RStudio. That gets me a nicer place to start.

We can see we've got this big function, `function.cl`. Guessing from the context, that's something to do with clustering, so we'll put that aside right now. There's a lot going on in that function, but we can see it returns two things, something that is industry exclusion and data table one.

![The code builds an output table and returns a list with `IND` set to `ind_exclude` and `Data` set to `data_table_1`.](images/00217.jpg)

Inspecting the clustering function’s output.

Maybe we could run this `function.cl`. How do we run that? Takes a data frame. How's it used down here? The `df`, but I think this `df` needs to be hoisted up here. We've got some sample data.

I get an industry and the data, and now that I made that change, let's see if that app works now. Still doesn't do anything. Let's keep working. Let's reduce the UI a little bit.

![The app displays a “Clustering” heading and a Reset button, but no table or other results.](images/00270.jpg)

The Shiny app after the data change.

This title panel doesn't do anything. This is simple, so I don't need any extra layouts. I'm going to rip all that out to make my UI as simple as possible.

![The UI now contains only the Reset button and DTOutput("tabela"). The help pane shows documentation for DT output and rendering functions.](images/00298.jpg)

The simplified UI and DT documentation.

What do we do? We're calling this with a reactive. What is going on here? This doesn't need to be reactive since it's called with all constants. That means we can remove the parentheses around that, and that's got a bunch of extra ones.

![The editor assigns function.cl(df) directly to Modelcl, while the table code still calls Modelcl() when extracting its first element.](images/00334.jpg)

Removing unnecessary reactivity from the model call.

Let's call this excluded, and let's call this data. We don't need those, and I need this return, so let's get rid of that. Actually, I will save it.

It's complaining that I haven't supplied a `k`. Looks like it's being defaulted to four down there, so let's delete that. Now let's move that to the top.

![The function ends with a list containing excluded = ind_exclude and data = data_table_1. Above it, the output table is assembled and aggregated.](images/00403.jpg)

Naming the function’s returned values.

We've got output end, that doesn't exist here, but that's going to be a table of the industries. But I think when we ran this before, it's going to be a number, so let's put a text and text output here. Call it excluded.

Output excluded. This is for debugging, so I'm going to use `renderPrint`, `model.cl`, `model.cl`. I want to re-execute this function so I get my new names. Excluded. We'll leave that there for now.

![The console shows the result of running function.cl(df): IND is 5, and Data contains a four-row cluster table.](images/00455.jpg)

Inspecting the clustering function’s output.

We've got some big observe block here. Let's confirm status. That looks like it gets set once. I'm going to simplify this and add another action button called confirm.

We'll observe event input confirm. That'll come up every time I click that button. Then let's get rid of all the conditioning in there so this is always going to work.

![The server code prints Modelcl$excluded for debugging and uses observeEvent(input$confirm) to open a confirmation alert identifying the excluded industry.](images/00527.jpg)

Simplifying the confirm event.

I think I can get rid of this confirmed status, which I'm hoping, guessing, isn't important. Remove that, and then I think that means we can remove this reset button as well. Let's see, why am I getting a syntax error there?

Let's run this again. This is great. Now I have some output, which is great. If I click confirm, it's excluding industry five.

![The table lists four clusters with industries, coverage and potential. Industry 5 is absent from the listed industries; a separate output above the table shows 5.](images/00565.jpg)

The Shiny app displays a cluster table.

![Over the dimmed table, a dialog says industry 5 is being excluded from clustering and offers “Not yet” and “Confirm” buttons.](images/00571.jpg)

A confirmation dialog identifies the excluded industry.

That's all very well and good, but what do we want to do with this? What's going on here? There's no point requiring that since it's not reactive. That is this.

Data table there. We don't need this explicit return. Data table one. Same as before. Let's get rid of these options because they don't seem to be relevant either.

![The explicit return has been removed, but the paging options remain. The console reports that object 'data_table_1' was not found in the ordering operation.](images/00645.jpg)

The table-rendering code has been shortened.

Now we've got the data table. Now we can go back. We're not using plot here. Are we using kableExtra?

We're using the tidyverse. Let's restart R, reload that. We're using that that is empty. If it's not empty. If the length is greater than zero.

That looks like the only use of the tidyverse there. Can remove artist, restart R, rerun that. Looks like we don't need artist. What about geosphere? Let's restart that again just to be sure. We do need geosphere. Restart R, delete kableExtra.

I think we can get rid of DT because there's a data table built into Shiny. In fact, that's not even related to the thing, so we could call it data table. Let's `dataTableOutput`. Restart R again, check that that is okay.

Where is the data table coming from? I think now. Again, closer, and we don't even need a data table there. We could call it `tableOutput` and `renderTable`. Why add complexity to a reprex when we don't need it?

![With Shiny, geosphere, and shinyWidgets loaded, the console reports that it cannot find datatable. The help pane lists DT and shiny as packages containing renderDataTable.](images/00790.jpg)

Checking the table-rendering dependency.

We're getting closer. In fact, we should keep these the same, I guess. We've got a lot simpler.

![The app shows a confirm button, the printed value 5, and four cluster rows. The Industries column lists 1, 2, 6; 3; 4; and 7, with industry 5 absent.](images/00829.jpg)

The simplified Shiny app displays its output table.

Let's see if we can simplify `confirmSweetAlert`. Let's eliminate all of these arguments. Text. We don't need to do this. Excluding cluster. Simplify that because the styling doesn't matter. Do we have to supply a type? Sounds like it is a question. And we don't need to even.

We should change this to excluded as well so we can tell what's happening. Let's call this cluster. We won't use random capital letters because it's hard to type. Let's call it clustering to make it a little more. Run the whole thing again.

![The clustering object supplies both the excluded value printed in the app and the text in the confirmation dialog. Its data component supplies the rendered table.](images/00915.jpg)

The simplified server code uses consistent names.

The original question was the output table is generated with industry five excluded, but don't want to. How do we choose which ones are excluded? Let's see what's going on inside this function.

It seems like the problem is that the exclusion is happening in this function, so let's pull that out. Now we need somewhere to do the exclusion.

![The highlighted filtering loop sits directly above the code that calculates distances, performs hierarchical clustering, and assigns cluster labels.](images/00962.jpg)

Exclusion precedes clustering.

Probably it's a little easier, rather than doing this in a dialog box, to understand what the flow is, to start with a select input. We'll call that exclude industries. Yes or no.

![In the Shiny UI code, the speaker begins typing a select input beneath the confirm button; RStudio suggests selectInput. The server code below still contains the confirmation dialog.](images/01005.jpg)

Adding a selection input.

Now we'll do this cluster data. We want a reactive: if input exclude equals yes, we want to exclude it. Otherwise, we want the data to be—we might as well pull this out. We might as well order it here, and then we can simplify that even further. Then we're getting rid of this input confirm.

If it's excluded, let's put a browser statement there so I can see what I'm playing with. We want to exclude it. Data looks like this. I think industries is a list column. Oh, yeah, it's a list column. Oh no, it's not a list column. It's all pasted together.

![In RStudio, a browser() call sits inside the condition for excluding data. Execution is paused at the Browse prompt, and the environment lists data with four observations and four variables.](images/01082.jpg)

Pausing the cluster-data reactive for inspection

How did that happen? I wonder if we can find that. We can't find that. Don't know what's going on here. I'm going to hack my way around the problem, and we'll split these apart.

Cluster, we'll do data industries. We'll split by that. Cluster. We'll call that clusters. We'll call that industries.

![A str_split call is being added to the exclusion branch. The console reports that it could not find the function str_split.](images/01150.jpg)

Attempting to split the industry strings

Then we want to do a `sapply`. We do something quick and dirty. Industries function. Each industry, is clustering excluded in that? That's not what I wanted. Industries.

![The code now uses strsplit and begins an sapply call. The console shows four list elements: “4”, “5”, “3”, and separate values “1”, “2”, “6”, and “7”.](images/01179.jpg)

Applying a function to the split industries

Oh, I need to make this numeric. An `x`. I'm doing a bunch of code here because I don't understand how this function up here works. We'd much better fix this higher up, but since I don't understand that, I'm going to hack my way around it, and we will exclude those.

![In RStudio, the code converts each split industry list to numeric before checking for the excluded value. The console returns FALSE, TRUE, FALSE, FALSE.](images/01212.jpg)

Testing the industry exclusion condition.

We better call those `keep`. Better call it `drop`. We want all the rows except the ones we've dropped. Check that, and there we go. That looks good.

![The code assigns the membership test to `drop` and adds a line intended to retain the rows not marked for removal.](images/01235.jpg)

Adding a row exclusion step.

I'm going to quit that, quit the browser, restart the app. `industries` not found. I accidentally deleted too much before. `industries`, `data`, `industry`. Non-character argument.

I'm clearly messing something up, so let's put my browser back in, rerun the whole thing. This line work? Nope. `Data`. Of course, it's a capital letter at the start.

![The console shows a non-character argument error from using `data$industry`. Printing the data reveals the column is named `Industries`, with a capital I; the editor now uses that name.](images/01285.jpg)

Debugging the industry column reference.

That looks better. Run that again. Now we can choose whether or not to include the industries. Let's go ahead and delete this.

I've solved the problem in passing, but a nice little app that, if I was still struggling with, I could still share with someone else. If I was going to share this, if I'd written this code, I'd also go through and make this as simple as possible, because in this case, it turned out the problem really was inside this function because it wasn't giving us enough control to do what we wanted in the app.

I'm going to leave it there. Hopefully, you got something from that. Pretty standard process I follow when I am creating a reprex for someone or myself.

![The script shows an “Exclude industries” selector and server code that filters matching industries from the data. The console shows the app listening on a local address.](images/01344.jpg)

The Shiny reprex in RStudio
