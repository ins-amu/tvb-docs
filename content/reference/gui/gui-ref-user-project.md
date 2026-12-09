---
title: User & Project Areas
---

# Web Interface: User & Project Areas

## User

TVB Settings
............

Once started, TVB should automatically open your default browser and start on 
the default `http://127.0.0.1:8080/settings/settings`. If not, you should 
manually open your favorite browser from our list of supported browsers and 
open the before mentioned URL. This should open up the following settings page:

```{figure} figures/settings.webp
:alt: Settings Page
:width: 85%

Settings Page
```

These are the configurable settings for TVB. Note that the `Name` of the administrator
is the only one that cannot be changed later on. The others will be accessible afterward
from the profile page of the administrator. These settings are:

Administrator User Name:
    the name of the administrator. Default value here is `admin`.
    Remember it, as you will need this account for validating other accounts created with `Register` function.

Password:
    the password of the administrator. Default value here is `pass`.
    Remember it, as you will need it at a first login.
    This password can be changed later by clicking the `Change password` link, from the profile page
    (available only after a login).

Administrator Email:
    the email of the administrator. Emails requesting validations for new users will
    be sent to this address. This can be changed by clicking the `edit` link from the
    profile page.

Root folder for all projects:
    this is the root storage for TVB. All your projects will be stored here, as well
    as the logging file and the files used as input and output for the backend server.
    Please provide here a valid folder path, on a drive which has enough space for storing TVB data.
    This field will be present on the settings page later on, but you won't be able to change it.
    In case you are forced to change this path/folder, we recommend that you export your
    existing projects, stop TVB, start it with the clean option (and configure
    new folder) and then import your projects back into the system.

Max Disk Size (in MB):
    Is the amount of disk space that you (as administrator) can specify as the
    limit for each user, to occupy with TVB data. When a user exceeds this limit,
    they are no longer allowed to run simulations or other operations producing
    data. When this limit is exceeded, the user will still be able to
    visualize their previously created data, and, if desired, to remove data for making space for new results.
    For instance:

        - A default region level simulation with length 1000 ms takes
          approximatively 1 MB of disk space.
        - A surface level simulation, with Local Connectivity pre-computed,
          Raw monitor and length of 10 ms takes 280 MB.

    Default value here is 5GB. We validate upon setup that a value not greater than the available physical
    disk free space is specified. In case you later get errors when running simulations (with `disk full`
    messages), but you still have free space on your hard-drive, feel free to come on this settings page and
    increase this value of space allocated to TVB.

DB engine:
    For benchmarking purposes currently supported are *sqlite* and *postgresql*
    databases. You will need to provide a valid database URL in case you choose
    postgresql. In the case of sqlite a default `tvb-database.db` will always
    be used. Please take into consideration that when switching to a new database
    **your existing data will be lost**.

Server name:
    usually the IP of the server that will run TVB. You can also leave it as the default
    if you are just running TVB locally.

Cherrypy port:
    the port used by cherrypy. You need to make sure this port is not used by some other
    application otherwise TVB will not start.

Deploy on cluster:
    set true if you want to run TVB on a cluster environment.

RPC server:
    if you are not running on a cluster, this will be the port used by the backend server. If
    `Deploy on cluster` is checked this will not be used.

Maximum number of vertices: 
    maximum number of vertices for a surface.

After selecting your desired settings press the `Apply` button. This will restart TVB with the
new settings. The restart could take a few minutes.

Login
.....

In order to access TVB, you need to have a user account.

There is a single Administrator account in TVB (created when installing the application).
Its default user-name and password are **admin** and **pass** (exactly these words).
These are the default values, but when you setup TVB for the first time (section `Settings` from above)
you can specify different values, if wanted. Please remember what you specify for this Administrator account,
as you are the sole responsible for it (TVB being installed in your own environment
we have no control of your storage).
With the Administrator account you will be able to later validate other TVB accounts.

```{figure} figures/user_login.webp
:alt: TVB login page
:width: 85%

TVB login page
```

Register
........

If you want to create a new user in TVB, you should `register` using the corresponding link
(available on the `User Login` page), which takes you further to the following form:

```{figure} figures/register.webp
:alt: TVB register page
:width: 85%

TVB register page
```

When the `register` button is clicked (on the right), an email is sent to `ADMINISTRATOR_EMAIL`
address. It is the administrator's task to validate the new account. The
administrator needs to be logged in to validate an account. Without validation from the administrator, you will not
be able to use the new accounts. For details on how `validation` is done, see the `User Profile` section.

User Profile
............

This area is available after you login and gives you some basic information, such as:

- current logged user-name, and his role (left column)
- how much disk space is occupied with TVB Data created by current user (left column, `Data` field)
- what version of TVB you are currently running (top of the right column)
- a summary of recent changes to TVB software (right column)
- availability of updated versions of TVB (when a new version is available, a tooltip will appear on the top of the User-pages).

```{figure} figures/user_profile.webp
:alt: The User details page (also called `User Profile`)
:width: 85%

The User details page (also called `User Profile`)
```

You have also functionality on this page:

- `Manage other users` (available on the left column, only when logged with Administrator account), takes you to a page
  for validating or invalidating other user accounts (accounts created with the `register` function)
- access `TVB Settings` (same settings as in the first setup of TVB; although some of the fields become read-only after the first setup)
- change the password and the email address for current logged user (also links on the left column)
- enable or disable `Online Help` for current user. By `Online Help` we mean a bunch of question marks spread all over
  the application which can display a tooltip when clicked).
  In case you find the question marks annoying, feel free to disable them for your user from this page.
  Some pages will take longer to load when `Online Help` is on.
  You might want to disable it once you feel confident with the interface.
- logout function (button on the right side)

```{figure} figures/users_management.webp
:alt: User's Management Page (available for admin only)
:width: 85%

User's Management Page (available for admin only)
```

:::{tip}

TVB is a web application, which gets deployed on every computer where TVB_Distribution is downloaded and
*tvb_start* command is executed. This happens usually in a local environment; which means that the user and
resource management will be done locally, in that instance, and not in a centralised manner.

When TVB is started for the first time, you will see a settings page, where you can define the administrator
account of that TVB instance. Default that is: **admin / pass** (exactly these words).

If you are using TVB in a single-user manner (not shared with other colleagues), feel free to use only this
user while working with TVB; you do not need to bother with creating/registering other accounts.
It is although recommended for you to change the password and the email address for this administrator account,
especially if you are working in a LAN and your computer is not having a strong firewall.

```{figure} figures/user_change_account.webp
:alt: user change account
:width: 90%
```

Changing current user's email address and password

If you are using TVB in a shared environment (e.g. installed on a server and accessed from remote by multiple
people), you could follow the following steps:

- register accounts (optional)
- login with administrator
- check admin's profile page, link *Manage other users*
- in case you haven't registered accounts (step 1) you can now create new accounts using the button on the right
- check the *validate* checkbox for new users that you want active, and click *Save* to apply (see figure from previous page)
- from this very same page you can also invalidate some old users which you want to no longer be able to use TVB
:::

---

## Project

Projects are the way you organise data and simulations in TVB. They
correspond to directories where related data sets and simulation results
are stored.

Information on the currently selected project is always
available by clicking on the upper left corner of the interface:

```{figure} figures/project_info.webp
:alt: The main information about the selected project.
:width: 85%

The main information about the selected project.
```

The `Project` tab provides access to the projects that you have created within
TVB. The second level menu in the top left corner, next to the Project number,
allows you to navigate between five main subpages, each of which is described in
more detail in the sections below:

- List of All Projects
- Basic Properties
- Operations
- Data Structure
- Saved Figures
    
|

```{figure} figures/project.webp
:alt: The Project second level menu
:width: 85%

The Project second level menu
```

List of All Projects
....................

This page provides an overview of all the existing projects.
    
The star column allows you to select the currently active project.

Some columns display basic information such as the id, name and owner of a project.
The last column shows an estimated total size of a project. It is handy when you run out of disk space and want to clean up old big data.

The colored numbers represent the number of completed, in progress, pending, failed and cancelled operations.

The button columns are linking to the `Basic properties`_, `Operations`_ and `Data Structure`_ pages for the project.
Clicking any will also make that project the current one.

In addition to the list of existing projects, the right hand menu provides a
way to:

- Create a new project.
- Import an existing project structure (for example, Exported from a
  colleague's installation of TVB).

Upon first user registration, a default project is created for you:

```{figure} figures/default_project.webp
:alt: The default Project
:width: 85%

The default Project
```

Basic Properties
................

From this page you can export the project or delete it.

Also you can edit the current project's properties.
You are directed to this page when you first create a new project:

```{figure} figures/project_form.webp
:alt: The Project Properties page
:width: 85%

The Project Properties page
```

Note that the project name may not contain spaces.

If there are other users registered in the framework, you can choose to
share the project with them by checking their respective "Visible for"
boxes.

On the right side of the browser there is the `Action Column`.
There are buttons to delete or export the project.
The last two buttons allow you to save changes or go back to the `List of All Projects` page.

If you were creating a new project it should now be visible.

:::{warning}

Project properties cannot be edited while operations are running!
:::

Image Archive
.............

TVB provides you with the possibility of saving image snapshots.

From this page you can manage all the images stored within the current working 
`Project`, as well as:

- edit figure title,
- create categories to group your images,
- search through your figure collection,
- visualize, download and delete your images.

:::{note}

Only the current project figures will be available. If you want to visualize 
images from another project, you will have to switch to that project.
:::

```{figure} figures/project_image_archive.webp
:alt: The Image Archive page
:width: 85%

The Image Archive page
```

Operations
..........

A table with the history of operations related to the currently selected
project is displayed. From this board the user can filter, view, reload or
cancel any operation:

```{figure} figures/default_operations.webp
:alt: The operation page with default operations
:width: 85%

The operation page with default operations
```

Data Structure
..............

This page shows all datatypes of a project in a tree view.

This tree has three levels. Each level groups the datatypes.
The first level groups by the state of a datatype, then each state group is further divided in groups for each subject.
The leaf nodes are all datatypes of the project.

You can change the criteria of this grouping. Experiment with the level1 and level2 drop down menus found above the tree.

Besides grouping the datatypes you may also filter them.
The left-most area of the Data Structure page contains basic filters for the
centrally displayed entities.
We display fixed filters (entities declared relevant / irrelevant) of free-text
filtering (when using the input text field and then pressing Button 'Filter').
Filtering based on free-text searches into all fields of an entity, and it is case insensitive.

```{figure} figures/data.webp
:alt: The data structure of the default project.
:width: 85%

The data structure of the default project.
```

Note that the color of the datatype icons in the tree view indicate their category:

1. Green are the raw datatypes. These are mostly imported in TVB (eg. connectivities, surfaces, sensors etc.)
2. Yellow are adjacent datatypes. These usually imported in TVB (eg. lookup tables and matrices etc.)
3. Red are time series datatypes either created by simulations or imported.
4. Blue are analyser results.
5. Pink are some datatypes created by TVB (eg. stimuli, local connectivities etc.)

Selecting a data node in the Tree structure causes an overlay to appear.

From this overlay, the user can:

- edit metadata
- launch `Analyzers` and `Visualizers`
- link data to other projects
- export data.

```{figure} figures/data_overlay.webp
:alt: A data nodes overlay
:width: 85%

A data nodes overlay
```

On the most-right area of this page, an `upload` button appears. This
launches an overlay with tabs for each type of TVB-compatible data:
    

```{figure} figures/data_uploaders.webp
:alt: The data upload overlay
:width: 85%

The data upload overlay
```

For a detailed description of the supported file formats see [Data Requirements & Formats](../../user-guide/data/requirements.md)

Launching any uploader with success will generate you a new leaf in the Tree 
displayed centrally on this page.

.. this is a hack needed by the online help. The Project page docs have to include the
   visualizers docs because visualizers launched from the project page live in it's context.
   The body of the only directive is emitted only when the online_help tag is defined
