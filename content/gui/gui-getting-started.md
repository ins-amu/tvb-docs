---
title: Getting Started (GUI)
bibliography:
  - ../references.bib
---

# Getting Started with the TVB Web Interface

:::{note} About this GUI tutorial
This tutorial walks through **The Virtual Brain Web Interface (`tvb-framework`)**, available as a downloadable desktop/web application from [thevirtualbrain.org](https://www.thevirtualbrain.org/tvb/zwei/brainsimulator-software). For Python scripting workflows, start with the [Quickstart guide](../getting-started/quickstart-guide.ipynb). See the [Web Interface Reference](../reference/gui/gui-ref-overview.md) for a full area-by-area guide.
:::

First things first: we use `tvb-data`, which ships inside `TVB_Distribution` (at `TVB_Distribution/tvb_data/Lib/site-packages/tvb_data`) or can be downloaded from [Zenodo](https://zenodo.org/record/14992335). You can also download the sample `ModelingEpilepsy.zip` project from the [TVB sharing area](https://www.thevirtualbrain.org/tvb/zwei/client-area/public) (or Zenodo demonstration datasets).

## Objectives

This tutorial presents the basic steps to upload a project, manage users, import datasets, share data with other users, link data across TVB projects, and export datatypes for offline analysis in Python, MATLAB, or R.

---

## Adding a New User

In this exercise we assume that multiple users are working with the same TVB installation.

1. By default you are logged in as the **Admin** user.
2. Change the admin email address.

```{figure} figures/Users_ChangeAdminEmail.webp
:alt: Changing the Admin user email address
:width: 80%

Updating the Admin account email address in the User area.
```

3. Create a user account for someone else by registering a new user.

```{figure} figures/Users_AddNewUser.webp
:alt: Registering a new TVB user
:width: 80%

Registering a second user account.
```

4. You will receive a notification email.
5. Make sure the new user account has been validated.

```{figure} figures/Users_ValidateNewUser.webp
:alt: Validating a new user account
:width: 80%

Validating the new user in the administration panel.
```

6. Log back in with the Admin account.

---

## Creating, Importing, Exporting, and Deleting Projects

We assume that you have already created an account on your machine; otherwise you can work with the default **admin** account. Normally when you start TVB, the **Default Project** from `tvb_data` is already imported. If not, see step 4 below to import a project.

1. Go to **Project → List of all projects**.
2. In the right column, bottom corner, click **Create new project**.

```{figure} figures/Projects_ListOfAllProjects1.webp
:alt: Click Create new project on List of all projects
:width: 80%

The List of all projects page showing the Create new project action.
```

3. Choose a project name (e.g., `NewProject`), optionally add a description, and click **Save Changes** in the bottom-right corner.

```{figure} figures/Projects_CreatingProjects.webp
:alt: Creating a new project and clicking Save Changes
:width: 80%

Entering project properties and saving changes.
```

The new project appears in the list of all projects.

```{figure} figures/Projects_ListOfAllProjects2.webp
:alt: Newly created project in the list of all projects
:width: 80%

The newly created project listed under Project → List of all projects.
```

4. To import a project, click **Import project structure** in the bottom-right corner.

```{figure} figures/Projects_Import.webp
:alt: Click Import project structure
:width: 80%

Opening the project import overlay.
```

Choose the `ModelingEpilepsy.zip` archive and click **Upload**.

```{figure} figures/Projects_ImportOverlay.webp
:alt: Selecting the project archive to upload
:width: 80%

Selecting `ModelingEpilepsy.zip` in the import overlay.
```

5. Wait while TVB unpacks and registers the datatypes (this may take a few minutes).

```{figure} figures/Projects_Wait.webp
:alt: Import progress indicator
:width: 80%

Project import in progress.
```

6. The imported project now appears in **List of all projects**.

```{figure} figures/Projects_Done.webp
:alt: Imported project visible in the project list
:width: 80%

The imported project ready to use.
```

7. To export a project, click the **Edit (pencil)** icon to the left of the project name.

```{figure} figures/Projects_PencilIcon.webp
:alt: Project pencil icon
:width: 80%

Clicking the pencil icon to open project properties.
```

This opens the **Properties** page of the project. Click **Export Project**.

```{figure} figures/Projects_PropertiesPage.webp
:alt: Project Properties page with Export button
:width: 80%

Project Properties page showing the Export and Delete controls.
```

8. To delete a project, click the **Delete** button on the same page and confirm.
9. To select your active working project (e.g., `ModelingEpilepsy`), click the **star** icon next to its name.

```{figure} figures/Projects_SelectCurrentProject.webp
:alt: Selecting the active project via the star icon
:width: 80%

Selecting the active project with the star icon.
```

---

## Importing a Connectivity

1. Working inside your newly created project, upload a connectivity ZIP file: go to **Project → Data structure** and click **Upload**. An overlay listing all supported data formats appears.
2. Select **Connectivity ZIP**.
3. From your `tvb-data` folder, select `tvb_data/connectivity/connectivity_96.zip`.

```{figure} figures/ImportConnectivity_Uploaders.webp
:alt: Supported upload formats overlay
:width: 80%

Selecting the Connectivity ZIP uploader.
```

4. Add a personalized tag to this newly created datatype (e.g., `conn_96`).
5. Save your changes.

```{figure} figures/ImportConnectivity_TagDatatype.webp
:alt: Adding a custom tag to an uploaded datatype
:width: 80%

Tagging the imported connectivity datatype.
```

---

## Link and Share

1. Select the connectivity datatype you want to share.
2. In the **metadata overlay**, switch to the **Links** tab. You will see a list of all your other projects.
3. Link this connectivity datatype to `SecondNewProject`.

```{figure} figures/LinkAndShare_LinksTab.webp
:alt: Links tab in the datatype metadata overlay
:width: 80%

Linking a datatype to another project from the Links tab.
```

4. Go to **Project → List of all projects** and switch to `SecondNewProject`.
5. Under **Project → Data structure**, the linked connectivity appears with its name in italics.

```{figure} figures/LinkAndShare_LinkedDatatype.webp
:alt: Linked datatype shown in italics
:width: 80%

A datatype linked from another project appears in italics.
```

6. Go back to **Project → List of all projects** and switch to `ModelingEpilepsy`.
7. Under **Project → Basic properties**, share the project with the second user account by checking the box next to their username.

```{figure} figures/LinkAndShare_LinkedProject.webp
:alt: Sharing a project with another user account
:width: 80%

Checking a user account to share the project.
```

8. Log out and log in as the second user: `ModelingEpilepsy` is now visible in their project list as well.

---

## Export and Read a Datatype

1. Select `ModelingEpilepsy` as your active project and go to **Project → Data structure**.
2. Click the **TimeSeriesRegion** node in the data graph.
3. In the overlay's **Export** tab, download only the time-series HDF5 file by clicking **TVB format (`.h5`)**, or choose **TVB Format with links** to include linked datatypes (such as connectivity and region mapping).

```{figure} figures/ExportDatatype.webp
:alt: Exporting a datatype with or without links
:width: 80%

Exporting a `TimeSeriesRegion` datatype in HDF5 format.
```

4. Rename the downloaded file if desired (e.g., `LinkAndShare_TimeSeriesRegion.h5`).

### Reading the exported HDF5 file in Python

From an IPython shell or Jupyter notebook (you can also launch Jupyter from `TVB_Distribution/bin/`):

```python
import h5py
import matplotlib.pyplot as plt

with h5py.File("LinkAndShare_TimeSeriesRegion.h5", "r") as f:
    print(list(f.keys()))        # ['data', 'time']
    print(list(f.attrs.keys()))  # TVB_* metadata attributes
    time = f["time"][:]
    data = f["data"][:, 0, :, 0]
    title = f.attrs.get("TVB_title", "TimeSeriesRegion")

plt.plot(time, data)
plt.xlabel("time [ms]")
plt.ylabel("amplitude [au]")
plt.title(title)
plt.show()
```

```{figure} figures/LinkAndShare_IpythonTimeSeriesRegion.webp
:alt: Exported TVB TimeSeriesRegion plotted in Python
:width: 75%

Plotting an exported TVB HDF5 time series with `h5py` and Matplotlib.
```

### Reading the exported HDF5 file in MATLAB

```matlab
hinfo = h5info('LinkAndShare_TimeSeriesRegion.h5');
data = h5read('LinkAndShare_TimeSeriesRegion.h5', '/data');
time = h5read('LinkAndShare_TimeSeriesRegion.h5', '/time');
plot(time, squeeze(data));
xlabel('time [ms]');
ylabel('amplitude [au]');
```

```{figure} figures/LinkAndShare_MatlabTimeSeriesRegion.webp
:alt: Exported TVB TimeSeriesRegion plotted in MATLAB
:width: 75%

Plotting an exported TVB HDF5 time series in MATLAB.
```

### Reading the exported HDF5 file in R

```r
library(rhdf5)
mydata <- h5read("LinkAndShare_TimeSeriesRegion.h5", "data")
mytime <- h5read("LinkAndShare_TimeSeriesRegion.h5", "time")
data <- drop(mydata)
plot(mytime, data[, 1], type = "l", xlab = "time [ms]", ylab = "amplitude [au]")
```

```{figure} figures/LinkAndShare_RTimeSeriesRegion.webp
:alt: Exported TVB TimeSeriesRegion plotted in R
:width: 75%

Plotting an exported TVB HDF5 time series in R.
```

---

## More Documentation & Support

Online help is available inside the web interface by clicking the green **Help (`?`)** icon next to each field. For peer-reviewed descriptions of the platform, see [@sanzleon2013] and [@woodman2014].

- **Next GUI tutorial:** [Building Your Own Brain Network Model (GUI)](gui-brain-network-model.md)
- **Web Interface Reference:** [User & Project areas](../reference/gui/gui-ref-user-project.md)
- **Community forum:** [tvb-users Google Group](https://groups.google.com/g/tvb-users)
