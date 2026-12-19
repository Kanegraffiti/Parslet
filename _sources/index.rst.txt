Welcome to Parslet
==================

.. container:: parslet-hero

   .. rst-class:: parslet-eyebrow

   Local-first Python workflows

   .. rst-class:: parslet-display

   Run the whole workflow, right where you are.

   Build small Python tasks, connect their outputs, and let Parslet run
   them in the right order. Start on a laptop, a Raspberry Pi, or Android
   with Termux. Local workflows don't need a cloud service.

   .. container:: parslet-actions

      :doc:`Install Parslet <install>`
      :doc:`Browse commands <cli>`

.. container:: parslet-quickstart

   .. rst-class:: parslet-card-title

   Try a workflow

   After installing Parslet and opening a source checkout, preview the
   example graph without running its task bodies:

   .. code-block:: console

      $ parslet run examples/hello.py --simulate

.. container:: parslet-pathways

   .. container:: parslet-card

      .. rst-class:: parslet-card-title

      Write your first workflow

      Learn how tasks, futures and dependencies fit together.

      :doc:`Walk through an example <usage>`

   .. container:: parslet-card

      .. rst-class:: parslet-card-title

      Run on battery power

      Configure power bands and keep essential tasks eligible.

      :doc:`Explore battery mode <battery_mode>`

   .. container:: parslet-card

      .. rst-class:: parslet-card-title

      Make runs observable

      Preview graphs, render diagrams, or capture timings and context.

      :doc:`See export options <exporting>`


.. toctree::
   :maxdepth: 2
   :caption: User Guide

   introduction
   install
   usage
   examples
   use_cases
   cli
   tasks
   battery_mode
   exporting

.. toctree::
   :maxdepth: 2
   :caption: Architecture

   architecture
   security
   compatibility

.. toctree::
   :maxdepth: 2
   :caption: Development

   contributing
   testing
   challenge
   benchmark_results
