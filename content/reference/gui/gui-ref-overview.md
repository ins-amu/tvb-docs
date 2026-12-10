---
title: Web Interface Reference
bibliography:
  - ../../references.bib
---

# Web Interface Reference

This reference documents **The Virtual Brain Web Application** (`tvb-framework`, migrated from the legacy `docs.thevirtualbrain.org` User Guide). For hands-on step-by-step walkthroughs, see the [GUI Tutorials](../../gui/gui-getting-started.md).

## Areas of the Web Interface

| Area | What it covers |
| :--- | :--- |
| **[User & Project](gui-ref-user-project.md)** | Account management, TVB settings, project creation/import/export, operations dashboard, data structure tree & graph |
| **[Simulator](gui-ref-simulator.md)** | Simulation Cockpit, Phase Plane tool, region & surface simulations, Parameter Space Exploration (PSE) |
| **[Visualizers](gui-ref-visualizers.md)** | 25+ interactive visualizers (Brain Activity, SVG/d3 & Animated Time Series, Dual Head, Volume, Topographic, PSE, FFT, Wavelet, Coherence, ICA/PCA) |
| **[Analysis](gui-ref-analyze.md)** | Built-in time-series, spectral, correlation, PCA/ICA, and Brain Connectivity Toolbox (BCT) analyzers |
| **[Stimulus](gui-ref-stimulus.md)** | Region- and surface-level spatiotemporal stimulus builders |
| **[Connectivity](gui-ref-connectivity.md)** | Connectivity Matrix Editor, 2D/3D viewers, connectivity measures, Space-Time explorer, and Local Connectivity kernels |

## Archival Workshop Handouts (PDF Downloads)

The original Tufte-LaTeX workshop handouts from the TVB Node 1 training series are preserved below as downloadable PDFs (including topics such as structural lesions and heterogeneous stimulation that were originally distributed as printed workshop manuals):

| Session | Topic | Download |
| :--- | :--- | :--- |
| Session 0 | Importing Projects & Configuring TVB | [PDF](../tvb-handout-01-importing-projects.pdf) |
| Session 1 | Building Your Own Brain Network Model | [PDF](../tvb-handout-02-building-brain-network-model.pdf) |
| Session 2 | Link and Share (Multi-User & Export) | [PDF](../tvb-handout-03-link-and-share.pdf) |
| Session 3 | Modelling Structural Lesions | [PDF](../tvb-handout-04-modelling-structural-lesions.pdf) |
| Session 4 | Stimulation and Heterogeneous Models | [PDF](../tvb-handout-05-stimulation-heterogeneous-models.pdf) |
| Session 5 | Modelling an Epileptic Patient (Region, Surface & MEG) | [PDF](../tvb-handout-06-modelling-epileptic-patient.pdf) |

---

## Web User Interface of TVB

The workflow of TVB is divided in six major activities.
The main menu of the web interface lays at the bottom of the page. It links to these six activities.

1. In **User**, the user can manage their account and TVB settings.

2. In **Project**, the individual projects are managed with all their data and infrastructure.

3. In **Simulator** large-scale simulations are defined and launched. Analysers and visualizers
   associated with a simulation are defined there.
   Their results, structural and functional data, are shown in panels.
   Having multiple panels allows having a quick overview of the
   current TVB model parameters, simulations and results.
   We consider the Simulator to be the core of TVB.

4. In **Analysis** experimental and simulated data can be analyzed.

5. In **Stimulus**, patterns of spatiotemporal stimuli can be generated.

6. And finally in **Connectivity**, the user can edit the connectivity matrices assisted by interactive visualization tools.

The typical workflow within TVB GUI proceeds through these steps:

1. a project is defined and/or selected and user data, (e. g. a connectivity matrix), are uploaded into this project

2. new data is obtained by simulating large scale brain dynamics with some set of parameters

3. results are analyzed and visualized

A history of launched simulations is kept to have the traceability of any
modifications that took place in the simulation chain.

The *TVB EduPack* on the **TVB main website** contains several video lectures guiding you step by step through TVB's web interface:

* [LEARN: How to interact with the GUI and script interface of TVB](https://www.thevirtualbrain.org/tvb/zwei/newswire-educase/single/42180-learn-how-to-interact-with-the-gui-and-script-interface-of-tvb), lecture by Paula Prodan & Mihai Andrei
* [LEARN: Hands-On: Introduction to the GUI](https://www.thevirtualbrain.org/tvb/zwei/newswire-educase/single/42183-learn-hands-on-introduction-to-the-gui), lecture by Paul Triebkorn


---

## Installing the Application

To download TVB check out the [download site](http://www.thevirtualbrain.org/tvb/zwei/brainsimulator-software)

The TVB software package can be used in 3 different configurations:

- on a single machine (personal usage).
  This machine will need to meet the [Application requirements](#application-requirements) for both the visualization and the computation/storage part.
  Any operation launched will use resources from current machine (graphic card, CPU, disk and RAM).

- in a client/server configuration, where TVB is installed on a server and made accessible to an unlimited number of users.

  This configuration is recommended when you have a powerful server to be used as back-end, where TVB is running and simulation or analysis operations are to be executed.
  The server machine will not require powerful graphics, as visualization will not be done here at all. Only the computation requirements from above will need to be met by the server.

  The visualization can be accessed from a personal computers by a browser (via HTTP).
  A network connection needs to exist between the server where TVB is running and the computer doing the visualization and access.
  `http://${SERVER-IP}:8080` is the default URL.

- using a cluster (similar with server installation, but with parallelization support).
  Please note that for cluster installations, OAR is expected to be configured separately from TVB and accessible to the user for which the TVB software is launched.

To install TVB unzip the package and it will create a folder TVB_Distribution.

TVB developers might need to install TVB [TVB source on GitHub](https://github.com/the-virtual-brain/tvb-root).

### TVB's interfaces

TVB has a web application GUI interface that can be accessed remotely.
See the [Web Interface Reference](gui-ref-overview.md) for how to use it.

It also has several flavors of scripting interfaces. These are powerful programmatic interfaces.
Unlike the GUI they are not meant be used remotely and their leaning curve is steeper.
See the [Console Interfaces](#console-interfaces-of-tvb) for usage.

### Launching the application

In the TVB_Distribution folder you should find a sub-folder `bin` with a number of scripts:

- tvb_start
- tvb_clean
- tvb_stop
- distribution
- jupyter_notebook

On Linux these scripts will have the `.sh` termination, on Mac the `.command` termination and on Windows the `.bat` termination.
We will omit the termination in this manual. For example if you are using Windows and tvb_start is mentioned
in this document then tvb_start.bat is meant. The examples below are for Linux.

These scripts will start and control TVB.

#### Launching the GUI

For Mac users the `TVB_Distribution` folder contains an application file `tvb-[version].dmg`.
To start TVB in your web browser double click `tvb*.dmg`, and follow the instruction to copy a `tvb-*.app`
into your Applications folder. The double click on the new `Applications\tvb-*.app`.
Please be patient, as depending on your computer resources, the startup process might take about 1-2 minutes.

```{figure} figures/install_mac_error.webp
:alt: Access error when launching TVB on Mac
:width: 85%

Access error when launching TVB on Mac
```

On the latest versions of MacOS, you should allow from `Settings --> Security and Privacy` the newly downloaded
executable to run.

```{figure} figures/install_mac_access.webp
:alt: Give access to TVB on Mac
:width: 85%

Give access to TVB on Mac
```

For Linux and Windows users, to start TVB in your web-browser, run the `tvb_start` script in `TVB_Distribution/bin`.
On all platforms you can also double click the script's icon.

```bash
$ cd TVB_Distribution/bin
$ ./tvb_start.sh
```

To make sure that no processes will remain open after you use the application,
you should always close TVB by running the `tvb_stop` script.

```bash
$ ./tvb_stop.sh
```

:::{note}
The first time you configure TVB, it will write a file *.tvb.configuration* in your `user home folder`.
In case you run into problems when this write is about to happen, you can set environment variable `TVB_USER_HOME`
to a value more appropriate for your environment (for example pointing towards TVB_Distribution unzipped location).
Specify a value for the environment variable `TVB_USER_HOME` in  `distribution` command file to have it ready for
multiple TVB runs.
:::

#### Launching scripting interfaces

There are more scripting interface flavors. They differ in what shell is used and in how many TVB services they use.
In the COMMAND_PROFILE interfaces you can use the data management facilities of TVB.
In the LIBRARY_PROFILE you use TVB as you would use a library and it will not manage data for you.

The most user friendly interface is the Jupyter notebook one. It is a LIBRARY_PROFILE interface.
It's shell is the browser based jupyter notebook.
To launch it run the `jupyter_notebook` script from the `TVB_Distribution/bin/` folder.

```bash
$ cd TVB_Distribution/bin
$ ./jupyter_notebook.sh
```

The `distribution` script is used from a terminal to control the TVB distribution.
Run `distribution -h` too get help with this command:

```bash
$ ./distribution.sh -h
```

To access the console interface, run in a terminal `distribution start COMMAND_PROFILE` or `distribution start LIBRARY_PROFILE`.
A Python shell will appear.

```bash
$ ./distribution.sh start COMMAND_PROFILE
```

### Configuring TVB

One of the first actions you will have to perform after starting TVB is to configure it.
If you are installing TVB for personal usage then the default configuration is sensible and you may accept it without detailed knowledge.

The default configuration will place TVB projects in a folder named TVB. This folder will be created in the users home folder.

* Linux: `/home/johndoe/TVB/`
* Windows >= 7: `c:\Users\johndoe\TVB`
* Mac : `/Users/johndoe/TVB`

However for a client server or cluster setup you will need to take some more time to configure TVB.
See the [Configuring TVB](#configuring-tvb-section) section for details.

### Users of TVB (registration and default account)

When TVB is started for the first time, you will see a settings page, where you can define the administrator account of that TVB instance.
Default that is: admin / pass (exactly these words).

```{figure} figures/settings.webp
:alt: settings
:width: 85%

```

If you are using TVB in a single-user manner (not shared with other colleagues), feel free to use only this user while working with TVB; you do not need to bother with creating/registering other accounts.
It is although recommended for you to change the password and the email address for this administrator account, especially if you are working in a LAN and your computer is not having a strong firewall.

```{figure} figures/user_change_account.webp
:alt: user change account
:width: 85%

```

If you are using TVB in a shared environment (e.g. installed on a server and accessed from remote by multiple people), you could follow the following steps:

- register accounts using the administrator account
- login with administrator
- check admin's profile page, link "Manage other users"
- check the "validate" checkbox for new users that you want active, and click "Save" to apply

```{figure} figures/user_login.webp
:alt: user login
:width: 85%

```

```{figure} figures/user_profile.webp
:alt: user profile
:width: 85%

```

```{figure} figures/users_management.webp
:alt: users management
:width: 85%

```

```{figure} figures/register.webp
:alt: register
:width: 85%

```

More details under GUI Guide -> Users chapter.

### Uninstalling TVB

To uninstall, stop TVB, then simply delete the distribution folder, `TVB_Distribution/` :

```bash
$ ./tvb_stop.sh
$ rm -r TVB_Distribution/
```

This will not remove user data.

### Upgrading the Application

To upgrade to a new version, uninstall the current version then install the new distribution.

Do **not remove** your TVB projects stored in home_folder/TVB !
The first run after update will migrate your projects to the new version.

### Removing user data

To purge all user data stored by TVB on your machine run the `tvb_clean`.
It will reset your TVB database and delete **all** data stored by TVB. Be careful!
Use this to get to a clean state, as if TVB had just been installed and never used.

:::{note}
You **do not** have to do this to uninstall or update TVB !
:::

```bash
$ # This will delete all TVB projects and configuration !
$ ./tvb_clean.sh
```

The above operation will not touch `TVB_Distribution`, which represents your downloaded TVB app,
but only TVB generated user data, as result of using the GUI interface, mainly.

### Finding TVB Demo Data

We keep TVB demo data versioned on Github: https://github.com/the-virtual-brain/tvb-data.
There you can find a Default TVB Project, structural Connectivity, Surfaces, Mappings, Sensors, etc.

TVB application comes with a subset of this demo-data,
which can be found inside `TVB_Distribution` under the following path:

- On Windows `TVB_Distribution/tvb_data/Lib/site-packages/tvb_data/`
- On Linux `TVB_Distribution/tvb_data/lib/python3.x/site-packages/tvb_data/`
- On Mac `TVB_Distribution/tvb.app/Contents/Resources/lib/python3.x/tvb_data/`

:::{note}
Everything under `TVB_Distribution` is not to be removed or edited.
:::

The files under `TVB_Distribution/..../tvb_data` and the git repository `tvb_data`,
can be used together with the GUI and/or the script interfaces, or taken as reference by you,
when creating TVB compatible dataset.

### Supported operating systems

The current TVB package was tested on :

- Debian Stretch.
  Other Linux flavors might also work as long as you have installed a glibc version of 2.14 or higher.

- Mac OS X 10.13 High Sierra.

- Windows 10 and Windows 8.

(application-requirements)=
### Application requirements

As TVB redefines what's possible in neuroscience utilizing off-the-shelf computer hardware, a few requirements are essential when using the software.

Requirements for front-end visualization:

- **High definition monitor** -
  Your monitor should be capable of displaying at least 1600 x 1000 pixels. Some views might be truncated if TVB is run on smaller monitors.

- **WebGL compatible browser** -
  We've tested the software on the latest versions of Mozilla Firefox, Apple Safari and Google Chrome.
  Using a different, less capable browser might result in some features not working or the user interface looking awkward at times.

- **WebGL-compatible graphics card** -
  The graphic card has to support OpenGL version 2.0 or higher. The operating system needs to have a proper card driver as well to expose the graphic card towards WebGL.
  This requirement only affects PCs, not (somewhat recent) Macs.

Requirements for computation/storage power, dependent on the number of parallel simulations that will be executed concurrently:

- **CPU power** -
  1 CPU core is needed for one simulation. When launching more simulations than the number of available cores, a serialization is recommended.
  This can be done by setting the "maximum number of parallel threads" (in TVB settings) to the same value as the number of cores.

- **Memory** -
  For a single simulation 8GB of RAM should be sufficient for region level simulations, but 16GB are recommended, especially if you are to run complex simulations.
  Surface level simulations are much more memory intensive scaling with the number of vertices.

- **Disk space** is also important, as simulating only 10 ms on surface level may occupy around 300MB of disk space. A minimum of 50GB of space per user is a rough approximation.


---

(configuring-tvb-section)=
## Configuring TVB

The preferred method to configure TVB is from the web interface. See [TVB Settings](gui-ref-user-project.md#tvb-settings).

However if TVB is installed on a headless server (no GUI), then the web interface might not be available remotely.
See [Configuring a headless TVB](#configuring-a-headless-tvb).

(configuring-a-headless-tvb)=
### Configuring a headless TVB

In order to configure TVB in a headless environment, create a file named `.tvb.configuration` in the home directory
of the current OS user which is launching TVB.
Copy the following content and edit it to suit your needs.:

```text
MAXIMUM_NR_OF_OPS_IN_RANGE=2000
ADMINISTRATOR_EMAIL=jira.tvb@gmail.com
MAXIMUM_NR_OF_THREADS=4
WEB_SERVER_PORT=8080
LAST_CHECKED_CODE_VERSION=6507
USR_DISK_SPACE=5242880
DEPLOY_CLUSTER=False
ADMINISTRATOR_NAME=admin
LAST_CHECKED_FILE_VERSION=2
URL_VALUE=sqlite:////home/tvb_user/TVB/tvb-database.db
ADMINISTRATOR_PASSWORD=[[md5 of password]]
SELECTED_DB=sqlite
MAXIMUM_NR_OF_VERTICES_ON_SURFACE=300000
TVB_STORAGE=/home/tvb_user/TVB
```

Usually one would change the web server port and domain.
TVB will create a folder with project data named TVB (at the path specified by line starting with `TVB_STORAGE`).
By default it is located in the users home directory.
You can change the `TVB_STORAGE` to point to a different location.

Finally run the appropriate script for your platform (as described in the previous chapter), to launch TVB with the new settings.

### Setting up a client/server configuration

This is for when you want one TVB instance to service many users via the web interface.
In such a setup the console interfaces of tvb are not available to remote users.

It is likely that you will have to change http ports and the path where TVB will store project data.
Depending on the processing power of the server you might want to adjust the maximum number of operations threads and vertices.
You may also want to adjust the maximum disk quota for each tvb user.

In this highly concurrent setup we strongly recommended to use PostgreSQL as the metadata storage of TVB.

    1. You should install PostgreSQL DB, independently of TVB. For Windows user, see the next chapter on how this can be easily achieved.
    2. Create a database called `tvb`, in PostgreSQL
    3. Choose the postgres user that TVB will use to connect. Any user with rights over `tvb` database is ok.
       These are *not* tvb accounts but db accounts.
    4. Create a DB connection URI. Postgres URI's in TVB have this general form:

```text
postgresql+psycopg://postgres:root@[postresql-server-host]:[postgres-port]/tvb?user=[user]&password=[postgres-pwd]
# The angle bracketed expressions are placeholders that have to be replaced by values specific to your machine.
```

    5. Place the concrete connection URI in the TVB configuration using either the GUI or by editing the config file.

### Installing PostgreSQL on Windows

Getting PostgreSQL database up and running isn't too difficult on Windows:

    - Grab a copy for 32 or 64 bit from http://www.enterprisedb.com/products-services-training/pgdownload#windows
    - Install, noting the port number and user/pass. These will be later on needed in TVB, when writing the connection URL
    - [optional when using TVB Git repositories directly]
        * `pip install psycopg`, with the `PATH` set correctly for your Python installation, or
        * grab and install from http://www.lfd.uci.edu/~gohlke/pythonlibs/#psycopg
        * test `python -c "import psycopg"`, if ImportError, find libpq.dll (e.g. `c://program files/postgresql/9.3/bin`) and add it to the `PATH`.
    - open pgAdmin, right click databases, add a database named `tvb`, click ok, close pgadmin
    - stop, clean (this deletes all tvb previous data!) and start.
        * This cleanup is necessary if you have started TVB Distribution before and used sqlite DB.
        * in case you have important TVB data that should not be lost, you can always use Project Export, clean, restart, and then Project Import after the new DB backend has been set up.
    - in TVB GUI settings page, select `postgresql`, edit the port number (if not default `5432`) and DB password in the DB connection URL
    - validate db (by using the GUI button). It should be ok, if not: look at the output in terminal to see more details.


---

(console-interfaces-of-tvb)=
## Console Interfaces of TVB

TVB has several flavors of scripting interfaces. These are powerful programmatic interfaces.
Unlike the GUI they are not meant be used remotely and their leaning curve is steeper.

They are a great tool to build a reproducible workflow.
The sequence of actions performed in the GUI are recorded as operations but a python script using the
console interface is more detailed and exact.

From these interfaces you also have full access to the API's of TVB.

The interfaces differ in what shell is used and in how many TVB services they use.

### TVB Profiles

Some of the features of TVB are optional. The GUI uses all of them but the scripting interfaces may select a subset.
Two profiles may be scripted:

In the LIBRARY_PROFILE you use TVB as you would use a library and it will not manage data for you.

In the COMMAND_PROFILE interfaces you can use the data management facilities of TVB.
Datatypes will be organized in projects and saved in the User/TVB/ folder.
You cannot use the web visualizers.

### Ipython notebook shell

The most user friendly interface uses the LIBRARY_PROFILE by default.
It differs from the standard ipython notebook only by having the tvb modules available.
See the [Tutorials](../../tutorials/tut-index.md) for examples of how to use this interface.

Ipython will start in the demo folder. You will see a list of ipython notebooks.
These are the notebooks described in the [Tutorials](../../tutorials/tut-index.md).
With this interface you can run the demos interactively, edit them and create new notebooks.
Click a notebook to open it. Click the new drop-down to create a new one.

```{figure} figures/ipy_notebook_home.webp
:alt: The demo notebooks
:width: 85%

The demo notebooks
```

Once a notebook is open you can run the command cells by clicking them and pressing the play button.
See ipython notebook's documentation for more details.

```{figure} figures/ipy_notebook_open.webp
:alt: An open notebook
:width: 85%

An open notebook
```

### Terminal shell

If you are using TVB on a headless machine then IPython Notebook is not an option.
In this scenario TVB's shell is a simple python console shell.
To launch a python terminal in the command profile use

```bash
$ ./distribution.sh start COMMAND_PROFILE
Executing distribution.sh
>>>
```

And in the library profile

```bash
$ ./distribution.sh start LIBRARY_PROFILE
Executing distribution.sh
>>>
```

To work interactively in the Python shell you need a few tvb modules,
so typing something like the following will be useful in this profile:

```text
from tvb.simulator.lab import *
```

The above line will import all the scientific simulator modules as well as some datatypes
that wrap important data as the `Connectivity` matrix and cortical `Surface`.
Afterwards, you can use the terminal as a regular python shell.

The script (`distribution`) is located in the `bin` folder and it has platform specific terminations.

The `distribution` script can be used to launch other profiles as well.
The `WEB_PROFILE` will start the web interface. The following has the same effect as `tvb_start`

```bash
$ ./distribution.sh start WEB_PROFILE
```

Using the distribution script allows you to give additional options.
The `-reset` option will clean the TVB folder before starting the web interface

```bash
$ ./distribution.sh start WEB_PROFILE -reset
```

