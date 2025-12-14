ARLEM_ONTO_EX1 = """ @prefix : <http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xml: <http://www.w3.org/XML/1998/namespace> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@base <http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/> .

<http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology> rdf:type owl:Ontology .

#################################################################
#    Object Properties
#################################################################

###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasActionSteps
:hasActionSteps rdf:type owl:ObjectProperty ;
                rdfs:domain :Activity ;
                rdfs:range :Action ;
                rdfs:label "hasActionSteps"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasAugmentation
:hasAugmentation rdf:type owl:ObjectProperty ;
                 rdfs:domain [ rdf:type owl:Class ;
                               owl:unionOf ( :Activate
                                             :Deactivates
                                           )
                             ] ;
                 rdfs:range [ rdf:type owl:Class ;
                              owl:unionOf ( :Action
                                            :Predicates
                                            :Primitives
                                            :Warnings
                                          )
                            ] ;
                 rdfs:comment "Instruct the AR training system to play or display the augmentation with the target id provided"@en ;
                 rdfs:label "hasAugmentation"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasDestination
:hasDestination rdf:type owl:ObjectProperty ;
                rdfs:domain :Messages ;
                rdfs:comment "Define the target of the message through IRI"@en ;
                rdfs:label "hasDestination"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasDetactablesType
:hasDetactablesType rdf:type owl:ObjectProperty ;
                    rdfs:domain :Detectable ;
                    rdfs:range :DetectableType ;
                    rdfs:comment "May be either a marker or a workplace anchor relative to the workplace origin"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasInstruction
:hasInstruction rdf:type owl:ObjectProperty ;
                rdfs:domain :Action ;
                rdfs:range :Instruction ;
                rdfs:comment "Directives and prompts for the learner for this particular action step"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasOrigin
:hasOrigin rdf:type owl:ObjectProperty ;
           rdfs:domain :Workplace ;
           rdfs:range :Detectable ;
           rdfs:comment "Define the id of a detectable that marks the world origin for the workplace"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasPoi
:hasPoi rdf:type owl:ObjectProperty ;
        rdfs:domain [ rdf:type owl:Class ;
                      owl:unionOf ( :Activate
                                    :Deactivates
                                    :Persons
                                    :Places
                                    :Things
                                  )
                    ] ;
        rdfs:range :Poi ;
        rdfs:comment "Points of interest for the person, place or thing"@en ;
        rdfs:label "hasPoi"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasPrimitiveType
:hasPrimitiveType rdf:type owl:ObjectProperty ;
                  rdfs:domain :Predicates ;
                  rdfs:range :Primitives ;
                  rdfs:comment "Type is an instance of primitive.id (1.9.1a)"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasTriggerMode
:hasTriggerMode rdf:type owl:ObjectProperty ;
                rdfs:domain :Trigger ;
                rdfs:range :TriggerMode ;
                rdfs:comment "Define which triggering mode is enabled"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasType
:hasType rdf:type owl:ObjectProperty ;
         rdfs:domain :Devices ,
                     [ rdf:type owl:Class ;
                       owl:unionOf ( :Action
                                     :Activate
                                     :Apps
                                     :Deactivates
                                     :Detectable
                                     :Devices
                                     :Messages
                                     :Predicates
                                     :Warnings
                                   )
                     ] .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/involveObject
:involveObject rdf:type owl:ObjectProperty ;
               rdfs:domain :Workplace ;
               rdfs:range :Things ;
               rdfs:comment "A workplace is made up of various objects for carrying out the task"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/isActionType
:isActionType rdf:type owl:ObjectProperty ;
              rdfs:domain :Action ;
              rdfs:range :ActionType ;
              rdfs:comment "Define the type of the action"@en ;
              rdfs:label "isActionType"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/isActivating
:isActivating rdf:type owl:ObjectProperty ;
              rdfs:domain [ rdf:type owl:Class ;
                            owl:unionOf ( :Enter
                                          :Exit
                                        )
                          ] ;
              rdfs:range :Activate ;
              rdfs:comment "Augmentations that will be activated"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/isAugmentationType
:isAugmentationType rdf:type owl:ObjectProperty ;
                    rdfs:domain [ rdf:type owl:Class ;
                                  owl:unionOf ( :Activate
                                                :Deactivates
                                              )
                                ] ;
                    rdfs:range :AugmentationType ;
                    rdfs:comment "Specify which augmentation type the id refers to"@en ;
                    rdfs:label "isAugmentationType"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/isDeactivating
:isDeactivating rdf:type owl:ObjectProperty ;
                rdfs:domain [ rdf:type owl:Class ;
                              owl:unionOf ( :Enter
                                            :Exit
                                          )
                            ] ;
                rdfs:range :Deactivates ;
                rdfs:comment "Augmentations that will be deactivated"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/isDisplayedOn
:isDisplayedOn rdf:type owl:ObjectProperty ;
               rdfs:domain [ rdf:type owl:Class ;
                             owl:unionOf ( :Action
                                           :Activate
                                           :Deactivates
                                           :Trigger
                                         )
                           ] ;
               rdfs:range :ViewportType ;
               rdfs:comment "The visual area in which any instruction contained in the action is displayed"@en ;
               rdfs:label "isDisplayedOn"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/isLocatedAt
:isLocatedAt rdf:type owl:ObjectProperty ;
             rdfs:domain :Action ;
             rdfs:range :Places ;
             rdfs:comment "Refer to a particular place where the action happens"@en ;
             rdfs:label "isLocatedAt"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/isMessageType
:isMessageType rdf:type owl:ObjectProperty ;
               rdfs:domain :Messages .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/isOwnedBy
:isOwnedBy rdf:type owl:ObjectProperty ;
           rdfs:domain :Devices ;
           rdfs:range :Persons ;
           rdfs:comment "IRI of the owner of a device"@en ;
           rdfs:label "isOwnedBy"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/isReferingTo
:isReferingTo rdf:type owl:ObjectProperty ;
              rdfs:domain :Trigger ;
              rdfs:range [ rdf:type owl:Class ;
                           owl:unionOf ( :Action
                                         :Sensors
                                       )
                         ] .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/isTargeting
:isTargeting rdf:type owl:ObjectProperty ;
             rdfs:domain [ rdf:type owl:Class ;
                           owl:unionOf ( :Activate
                                         :Deactivates
                                       )
                         ] ;
             rdfs:range [ rdf:type owl:Class ;
                          owl:unionOf ( :Persons
                                        :Places
                                        :Things
                                      )
                        ] ;
             rdfs:comment "Reference to unique identifier of a tangible in the workplace model"@en ;
             rdfs:label "isTargeting"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/isTriggerType
:isTriggerType rdf:type owl:ObjectProperty ;
               rdfs:domain :Trigger ;
               rdfs:range :TriggerEntityType ;
               rdfs:comment "Specify type of the entity it is sensitive to. It is the type property in IEEE ARLEM"@en ;
               rdfs:label "isTriggerType"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/isTriggeredBy
:isTriggeredBy rdf:type owl:ObjectProperty ;
               rdfs:domain :Action ;
               rdfs:range :Trigger ;
               rdfs:comment "Specifies which different triggers instigate the state change from enter to exit of an action. It is equivalent to 'mode' in IEEE ARLEM"@en ;
               rdfs:label "isTriggeredBy"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/onEnter
:onEnter rdf:type owl:ObjectProperty ;
         rdfs:domain :Action ;
         rdfs:range :Enter ;
         rdfs:label "onEnter"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/onExit
:onExit rdf:type owl:ObjectProperty ;
        rdfs:domain :Action ;
        rdfs:range :Exit ;
        rdfs:label "onExit"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/startWith
:startWith rdf:type owl:ObjectProperty ;
           rdfs:domain :Activity ;
           rdfs:range :Action ;
           rdfs:comment "Reference to the IRI of the action to start with"@en ;
           rdfs:label "startWith"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/useDetactable
:useDetactable rdf:type owl:ObjectProperty ;
               rdfs:domain [ rdf:type owl:Class ;
                             owl:unionOf ( :Persons
                                           :Places
                                           :Things
                                         )
                           ] ;
               rdfs:range :Detectable ;
               rdfs:comment "Specify which detectable shall be used to recognize a place, a person or a thing"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/useDevice
:useDevice rdf:type owl:ObjectProperty ;
           rdfs:domain :Action ;
           rdfs:range :Devices ;
           rdfs:comment "Specify on which device to execute the action"@en ;
           rdfs:label "useDevice"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/useSensor
:useSensor rdf:type owl:ObjectProperty ;
           rdfs:domain :Detectable ;
           rdfs:range :SensorType ;
           rdfs:comment "The type of AR tracking subsystem to be used for its detection, routing the configuration data to the correct detection engine"@en .


#################################################################
#    Data properties
#################################################################

###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/HasPassword
:HasPassword rdf:type owl:DatatypeProperty ;
             rdfs:domain :Sensors ;
             rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasDescription
:hasDescription rdf:type owl:DatatypeProperty ;
                rdfs:domain [ rdf:type owl:Class ;
                              owl:unionOf ( :Activity
                                            :Instruction
                                          )
                            ] ;
                rdfs:range xsd:string ;
                rdfs:comment "More detailed instruction"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasDevice
:hasDevice rdf:type owl:DatatypeProperty ;
           rdfs:domain :Action ;
           rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasElse
:hasElse rdf:type owl:DatatypeProperty ;
         rdfs:domain :Ifs ;
         rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasKey
:hasKey rdf:type owl:DatatypeProperty .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasLanguage
:hasLanguage rdf:type owl:DatatypeProperty ;
             rdfs:domain :Activity ;
             rdfs:range xsd:language .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasMbox
:hasMbox rdf:type owl:DatatypeProperty ;
         rdfs:domain :Persons ;
         rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasMediaURL
:hasMediaURL rdf:type owl:DatatypeProperty ;
             rdfs:domain [ rdf:type owl:Class ;
                           owl:unionOf ( :Activate
                                         :Deactivates
                                       )
                         ] ;
             rdfs:range xsd:anyURI ;
             rdfs:comment "URL from which to load a JPEG or PNG image or MP4 video file"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasMode
:hasMode rdf:type owl:DatatypeProperty ;
         rdfs:domain :Trigger ;
         rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasName
:hasName rdf:type owl:DatatypeProperty ;
         rdfs:domain [ rdf:type owl:Class ;
                       owl:unionOf ( :Activity
                                     :Apps
                                     :Devices
                                     :Persons
                                     :Places
                                     :Things
                                     :Workplace
                                   )
                     ] ;
         rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasOption
:hasOption rdf:type owl:DatatypeProperty ;
           rdfs:domain [ rdf:type owl:Class ;
                         owl:unionOf ( :Activate
                                       :Deactivates
                                     )
                       ] ;
           rdfs:range xsd:string ;
           rdfs:comment "Configuration option for the augmentation"@en ;
           rdfs:label "hasOption"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasPersona
:hasPersona rdf:type owl:DatatypeProperty ;
            rdfs:domain :Persons ;
            rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasScale
:hasScale rdf:type owl:DatatypeProperty ;
          rdfs:domain [ rdf:type owl:Class ;
                        owl:unionOf ( :Predicates
                                      :Warnings
                                    )
                      ] ;
          rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasSymbol
:hasSymbol rdf:type owl:DatatypeProperty ;
           rdfs:domain :Warnings ;
           rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasTarget
:hasTarget rdf:type owl:DatatypeProperty ;
           rdfs:domain [ rdf:type owl:Class ;
                         owl:unionOf ( :Activate
                                       :Deactivates
                                       :Messages
                                     )
                       ] ;
           rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasThen
:hasThen rdf:type owl:DatatypeProperty ;
         rdfs:domain :Ifs ;
         rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasTitle
:hasTitle rdf:type owl:DatatypeProperty ;
          rdfs:domain :Instruction ;
          rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasTwitter
:hasTwitter rdf:type owl:DatatypeProperty ;
            rdfs:domain :Persons ;
            rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasType
:hasType rdf:type owl:DatatypeProperty ;
         rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasUrl
:hasUrl rdf:type owl:DatatypeProperty ;
        rdfs:domain [ rdf:type owl:Class ;
                      owl:unionOf ( :Apps
                                    :Ifs
                                    :Predicates
                                    :Sensors
                                  )
                    ] ;
        rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasUsername
:hasUsername rdf:type owl:DatatypeProperty ;
             rdfs:domain :Sensors ;
             rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasViewport
:hasViewport rdf:type owl:DatatypeProperty ;
             rdfs:domain [ rdf:type owl:Class ;
                           owl:unionOf ( :Action
                                         :Deactivates
                                       )
                         ] ;
             rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasWorkplace
:hasWorkplace rdf:type owl:DatatypeProperty ;
              rdfs:domain :Activity ;
              rdfs:range xsd:anyURI .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasX-offset
:hasX-offset rdf:type owl:DatatypeProperty ;
             rdfs:domain :Poi ;
             rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasX-rotation
:hasX-rotation rdf:type owl:DatatypeProperty ;
               rdfs:domain :Poi ;
               rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasX-size
:hasX-size rdf:type owl:DatatypeProperty ;
           rdfs:domain :Primitives ;
           rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasY-offset
:hasY-offset rdf:type owl:DatatypeProperty ;
             rdfs:domain :Poi ;
             rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasY-rotation
:hasY-rotation rdf:type owl:DatatypeProperty ;
               rdfs:domain :Poi ;
               rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasY-size
:hasY-size rdf:type owl:DatatypeProperty ;
           rdfs:domain :Primitives ;
           rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasZ-offset
:hasZ-offset rdf:type owl:DatatypeProperty ;
             rdfs:domain :Poi ;
             rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasZ-rotation
:hasZ-rotation rdf:type owl:DatatypeProperty ;
               rdfs:domain :Poi ;
               rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hasZ-size
:hasZ-size rdf:type owl:DatatypeProperty ;
           rdfs:domain :Primitives ;
           rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/shouldSelfRemove
:shouldSelfRemove rdf:type owl:DatatypeProperty ;
                  rdfs:domain [ rdf:type owl:Class ;
                                owl:unionOf ( :Enter
                                              :Exit
                                            )
                              ] ;
                  rdfs:range xsd:boolean ;
                  rdfs:label "shouldSelfRemove"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/visibilityTime
:visibilityTime rdf:type owl:DatatypeProperty ;
                rdfs:domain :Trigger ;
                rdfs:range xsd:integer ;
                rdfs:comment "For 'detect' triggers, a duration for the gaze lock may be specified"@en ;
                rdfs:label "visibilityTime"@en .


#################################################################
#    Classes
#################################################################

###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Action
:Action rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/ActionType
:ActionType rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Activate
:Activate rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Activity
:Activity rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Apps
:Apps rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/AugmentationType
:AugmentationType rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Deactivates
:Deactivates rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Detectable
:Detectable rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/DetectableType
:DetectableType rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Devices
:Devices rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Enter
:Enter rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Exit
:Exit rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Ifs
:Ifs rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Instruction
:Instruction rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Messages
:Messages rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Persons
:Persons rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Places
:Places rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Poi
:Poi rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Predicates
:Predicates rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Primitives
:Primitives rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/SensorType
:SensorType rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Sensors
:Sensors rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Things
:Things rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Trigger
:Trigger rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/TriggerEntityType
:TriggerEntityType rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/TriggerMode
:TriggerMode rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/ViewportType
:ViewportType rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Warnings
:Warnings rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/Workplace
:Workplace rdf:type owl:Class .


#################################################################
#    Individuals
#################################################################

###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/AR_interface
:AR_interface rdf:type owl:NamedIndividual ,
                       :Apps ;
              :hasName "HELP - XR" ;
              :hasType "prefab" ;
              :hasUrl "https://helpxr.univ-lorraine.fr/#features" ;
              rdfs:label "interface_AR" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/ComputerAnchor
:ComputerAnchor rdf:type owl:NamedIndividual ,
                         :Detectable ;
                :hasDetactablesType :anchor ;
                :useSensor :tracking .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/FrontComputer
:FrontComputer rdf:type owl:NamedIndividual ,
                        :Places ;
               :useDetactable :ComputerAnchor ;
               :hasName "Standing position in front of the computer"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/FrontPrinter
:FrontPrinter rdf:type owl:NamedIndividual ,
                       :Places ;
              :useDetactable :PrinterAnchor ;
              :hasName "Standing position in front of the 3D printer"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/LF2LAnchor
:LF2LAnchor rdf:type owl:NamedIndividual ,
                     :Detectable ;
            :hasDetactablesType :anchor ;
            :useSensor :tracking .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/PrinterAnchor
:PrinterAnchor rdf:type owl:NamedIndividual ,
                        :Detectable ;
               :hasDetactablesType :anchor ;
               :useSensor :tracking .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/WN_1
:WN_1 rdf:type owl:NamedIndividual ,
               :Warnings ;
      :hasScale 2.0 ;
      :hasSymbol "hotend" ;
      :hasType "image" ;
      rdfs:label "hotendWarning" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/WN_2
:WN_2 rdf:type owl:NamedIndividual ,
               :Warnings ;
      :hasScale 2.0 ;
      :hasSymbol "heatedbed" ;
      :hasType "image" ;
      rdfs:label "heatedBedWarning" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/act_1
:act_1 rdf:type owl:NamedIndividual ,
                :Activity ;
       :hasDescription "3D printing is an additive manufacturing process that creates physical objects from digital models by depositing material layer by layer" ;
       :hasLanguage "en" ;
       :hasName "Using a Raise3D E2 3D printer" ;
       :hasWorkplace "http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/wp_1" ;
       rdfs:label "3dPrintingWithRaise3DE2" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/action1
:action1 rdf:type owl:NamedIndividual ,
                  :Action ;
         :hasInstruction :instruction_power_on_printer ;
         :isActionType :type_action ;
         :isDisplayedOn :viewport_action ;
         :isTriggeredBy :trigger1 ;
         :onEnter :enter1 ;
         :onExit :exit1 ;
         :useDevice :hololens78459 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/action2
:action2 rdf:type owl:NamedIndividual ,
                  :Action ;
         :hasInstruction :instruction_load_filament ;
         :isActionType :type_action ;
         :isDisplayedOn :viewport_action ;
         :isTriggeredBy :trigger2 ;
         :onEnter :enter2 ;
         :onExit :exit2 ;
         :useDevice :hololens78459 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/action3
:action3 rdf:type owl:NamedIndividual ,
                  :Action ;
         :hasInstruction :instruction_level_bed ;
         :isActionType :type_action ;
         :isDisplayedOn :viewport_action ;
         :isTriggeredBy :trigger3 ;
         :onEnter :enter3 ;
         :onExit :exit3 ;
         :useDevice :hololens78459 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/action4
:action4 rdf:type owl:NamedIndividual ,
                  :Action ;
         :hasInstruction :instruction_start_print ;
         :isActionType :type_action ;
         :isDisplayedOn :viewport_action ;
         :isTriggeredBy :trigger4 ;
         :onEnter :enter4 ;
         :onExit :exit4 ;
         :useDevice :hololens78459 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/action5
:action5 rdf:type owl:NamedIndividual ,
                  :Action ;
         :isActionType :type_action ;
         :isDisplayedOn :viewport_action ;
         :isTriggeredBy :trigger5 ;
         :onEnter :enter5 ;
         :onExit :exit5 ;
         :useDevice :hololens78459 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/activate1
:activate1 rdf:type owl:NamedIndividual ,
                    :Activate ;
           :hasAugmentation :blinkingButton ;
           :hasPoi :poi_power_button ;
           :isAugmentationType :augmentation_type_action ;
           :isDisplayedOn :viewport_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/activate2
:activate2 rdf:type owl:NamedIndividual ,
                    :Activate ;
           :hasAugmentation :blinkingButton ;
           :hasPoi :poi_filament_load ;
           :isAugmentationType :augmentation_type_action ;
           :isDisplayedOn :viewport_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/activate3
:activate3 rdf:type owl:NamedIndividual ,
                    :Activate ;
           :hasAugmentation :blinkingButton ;
           :hasPoi :poi_leveling_screws ;
           :isAugmentationType :augmentation_type_action ;
           :isDisplayedOn :viewport_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/activate4
:activate4 rdf:type owl:NamedIndividual ,
                    :Activate ;
           :hasAugmentation :textLabel ;
           :isAugmentationType :augmentation_type_action ;
           :isDisplayedOn :viewport_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/activate5
:activate5 rdf:type owl:NamedIndividual ,
                    :Activate ;
           :hasAugmentation :textLabel ;
           :isAugmentationType :augmentation_type_action ;
           :isDisplayedOn :viewport_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/anchor
:anchor rdf:type owl:NamedIndividual ,
                 :DetectableType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/animation
:animation rdf:type owl:NamedIndividual ,
                    :Primitives ;
           :hasX-size "0.01"@en ;
           :hasY-size "0.01"@en ;
           :hasZ-size "0.01"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/audio
:audio rdf:type owl:NamedIndividual ,
                :Primitives .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/augmentation_type_action
:augmentation_type_action rdf:type owl:NamedIndividual ,
                                   :AugmentationType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/augmentation_type_predicate
:augmentation_type_predicate rdf:type owl:NamedIndividual ,
                                      :AugmentationType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/augmentation_type_primitive
:augmentation_type_primitive rdf:type owl:NamedIndividual ,
                                      :AugmentationType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/augmentation_type_warning
:augmentation_type_warning rdf:type owl:NamedIndividual ,
                                    :AugmentationType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/blinkingButton
:blinkingButton rdf:type owl:NamedIndividual ,
                         :Predicates ;
                :hasPrimitiveType :animation ;
                :hasScale 1 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/blinkingCircle
:blinkingCircle rdf:type owl:NamedIndividual ,
                         :Predicates ;
                :hasPrimitiveType :animation ;
                :hasScale 1 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/blinkingGrid
:blinkingGrid rdf:type owl:NamedIndividual ,
                       :Predicates ;
              :hasPrimitiveType :animation ;
              :hasScale 1 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/blinkingKey
:blinkingKey rdf:type owl:NamedIndividual ,
                      :Predicates ;
             :hasPrimitiveType :animation ;
             :hasScale 1 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/deactivate1
:deactivate1 rdf:type owl:NamedIndividual ,
                      :Deactivates ;
             :hasAugmentation :blinkingButton ;
             :hasPoi :poi_power_button ;
             :isAugmentationType :augmentation_type_action ;
             :isDisplayedOn :viewport_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/deactivate2
:deactivate2 rdf:type owl:NamedIndividual ,
                      :Deactivates ;
             :hasAugmentation :blinkingButton ;
             :hasPoi :poi_filament_load ;
             :isAugmentationType :augmentation_type_action ;
             :isDisplayedOn :viewport_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/deactivate3
:deactivate3 rdf:type owl:NamedIndividual ,
                      :Deactivates ;
             :hasAugmentation :blinkingButton ;
             :hasPoi :poi_leveling_screws ;
             :isAugmentationType :augmentation_type_action ;
             :isDisplayedOn :viewport_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/deactivate4
:deactivate4 rdf:type owl:NamedIndividual ,
                      :Deactivates ;
             :hasAugmentation :textLabel ;
             :isAugmentationType :augmentation_type_action ;
             :isDisplayedOn :viewport_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/deactivate5
:deactivate5 rdf:type owl:NamedIndividual ,
                      :Deactivates ;
             :hasAugmentation :textLabel ;
             :isAugmentationType :augmentation_type_action ;
             :isDisplayedOn :viewport_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/enter1
:enter1 rdf:type owl:NamedIndividual ,
                 :Enter ;
        :isActivating :activate1 ;
        :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/enter2
:enter2 rdf:type owl:NamedIndividual ,
                 :Enter ;
        :isActivating :activate2 ;
        :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/enter3
:enter3 rdf:type owl:NamedIndividual ,
                 :Enter ;
        :isActivating :activate3 ;
        :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/enter4
:enter4 rdf:type owl:NamedIndividual ,
                 :Enter ;
        :isActivating :activate4 ;
        :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/enter5
:enter5 rdf:type owl:NamedIndividual ,
                 :Enter ;
        :isActivating :activate5 ;
        :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/exit1
:exit1 rdf:type owl:NamedIndividual ,
                :Exit ;
       :isDeactivating :deactivate1 ;
       :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/exit2
:exit2 rdf:type owl:NamedIndividual ,
                :Exit ;
       :isDeactivating :deactivate2 ;
       :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/exit3
:exit3 rdf:type owl:NamedIndividual ,
                :Exit ;
       :isDeactivating :deactivate3 ;
       :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/exit4
:exit4 rdf:type owl:NamedIndividual ,
                :Exit ;
       :isDeactivating :deactivate4 ;
       :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/exit5
:exit5 rdf:type owl:NamedIndividual ,
                :Exit ;
       :isDeactivating :deactivate5 ;
       :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/hololens78459
:hololens78459 rdf:type owl:NamedIndividual ,
                        :Devices ;
               :hasName "LF2L HoloLens 2"@en ;
               :hasType "hololens"@en ;
               rdfs:label "LF2L HoloLens 2"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/image
:image rdf:type owl:NamedIndividual ,
                :Primitives ;
       :hasX-size "0.05"@en ;
       :hasY-size "0.05"@en ;
       :hasZ-size "0.05"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/instruction_clean_nozzle
:instruction_clean_nozzle rdf:type owl:NamedIndividual ,
                                   :Instruction ;
                          :hasDescription "Use the provided tools to carefully clean any residual filament from the nozzle" ;
                          :hasTitle "Clean nozzle" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/instruction_level_bed
:instruction_level_bed rdf:type owl:NamedIndividual ,
                                :Instruction ;
                       :hasDescription "Use the printer's bed leveling function and adjust the leveling screws as needed" ;
                       :hasTitle "Level print bed" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/instruction_load_filament
:instruction_load_filament rdf:type owl:NamedIndividual ,
                                    :Instruction ;
                           :hasDescription "Insert the filament into the extruder and follow the on-screen instructions to load it" ;
                           :hasTitle "Load filament" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/instruction_power_on_printer
:instruction_power_on_printer rdf:type owl:NamedIndividual ,
                                       :Instruction ;
                              :hasDescription "Turn on the printer using the power switch at the back and wait for initialization" ;
                              :hasTitle "Power on printer" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/instruction_start_print
:instruction_start_print rdf:type owl:NamedIndividual ,
                                  :Instruction ;
                         :hasDescription "Press start button to begin printing after all preparations are complete" ;
                         :hasTitle "Start print" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/label
:label rdf:type owl:NamedIndividual ,
                :Primitives ;
       :hasX-size "0.01"@en ;
       :hasY-size "0.01"@en ;
       :hasZ-size "0.01"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/marker
:marker rdf:type owl:NamedIndividual ,
                 :DetectableType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/poi_filament_load
:poi_filament_load rdf:type owl:NamedIndividual ,
                            :Poi .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/poi_leveling_screws
:poi_leveling_screws rdf:type owl:NamedIndividual ,
                              :Poi .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/poi_nozzle
:poi_nozzle rdf:type owl:NamedIndividual ,
                     :Poi .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/poi_power_button
:poi_power_button rdf:type owl:NamedIndividual ,
                           :Poi ;
                  :hasX-offset "0.5"@en ;
                  :hasX-rotation "0"@en ;
                  :hasY-offset "1.2"@en ;
                  :hasY-rotation "0"@en ;
                  :hasZ-offset "0.3"@en ;
                  :hasZ-rotation "0"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/raise3d_e2
:raise3d_e2 rdf:type owl:NamedIndividual ,
                     :Things ;
            :hasName "Raise3D E2"@en ;
            rdfs:label "3D Printer"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/textLabel
:textLabel rdf:type owl:NamedIndividual ,
                    :Predicates ;
           :hasPrimitiveType :label ;
           :hasScale 1 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/tracking
:tracking rdf:type owl:NamedIndividual ,
                   :SensorType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/trigger1
:trigger1 rdf:type owl:NamedIndividual ,
                   :Trigger ;
          :hasTriggerMode :trigger_click ;
          :isReferingTo :action1 ;
          :isTriggerType :triggerType_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/trigger2
:trigger2 rdf:type owl:NamedIndividual ,
                   :Trigger ;
          :hasTriggerMode :trigger_click ;
          :isReferingTo :action2 ;
          :isTriggerType :triggerType_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/trigger3
:trigger3 rdf:type owl:NamedIndividual ,
                   :Trigger ;
          :hasTriggerMode :trigger_click ;
          :isReferingTo :action3 ;
          :isTriggerType :triggerType_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/trigger4
:trigger4 rdf:type owl:NamedIndividual ,
                   :Trigger ;
          :hasTriggerMode :trigger_click ;
          :isReferingTo :action4 ;
          :isTriggerType :triggerType_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/trigger5
:trigger5 rdf:type owl:NamedIndividual ,
                   :Trigger ;
          :hasTriggerMode :trigger_click ;
          :isReferingTo :action5 ;
          :isTriggerType :triggerType_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/triggerType_action
:triggerType_action rdf:type owl:NamedIndividual ,
                             :TriggerEntityType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/triggerType_tangible
:triggerType_tangible rdf:type owl:NamedIndividual ,
                               :TriggerEntityType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/trigger_click
:trigger_click rdf:type owl:NamedIndividual ,
                        :TriggerMode .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/trigger_detect
:trigger_detect rdf:type owl:NamedIndividual ,
                         :TriggerMode .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/type_action
:type_action rdf:type owl:NamedIndividual ,
                      :ActionType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/type_reaction
:type_reaction rdf:type owl:NamedIndividual ,
                        :ActionType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/type_warning
:type_warning rdf:type owl:NamedIndividual ,
                       :ActionType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/video
:video rdf:type owl:NamedIndividual ,
                :Primitives ;
       :hasX-size "0.05"@en ;
       :hasY-size "0.05"@en ;
       :hasZ-size "0.05"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/viewport_action
:viewport_action rdf:type owl:NamedIndividual ,
                          :ViewportType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/viewport_reaction
:viewport_reaction rdf:type owl:NamedIndividual ,
                            :ViewportType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/viewport_warnings
:viewport_warnings rdf:type owl:NamedIndividual ,
                            :ViewportType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/raise3d-e2-ontology/wp_1
:wp_1 rdf:type owl:NamedIndividual ,
               :Workplace ;
      :hasOrigin :LF2LAnchor ;
      :hasName "Lorraine Fab Living Lab" ;
      rdfs:label "Lorraine Fab Living Lab" .


###  Generated by the OWL API (version 4.5.29.2024-05-13T12:11:03Z) https://github.com/owlcs/owlapi"""