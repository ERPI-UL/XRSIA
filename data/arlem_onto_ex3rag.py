ARLEM_ONTO_EX3 = """@prefix : <http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xml: <http://www.w3.org/XML/1998/namespace> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@base <http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/> .

<http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology> rdf:type owl:Ontology .

#################################################################
#    Annotation properties
#################################################################

###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasPassword
:hasPassword rdf:type owl:AnnotationProperty .


#################################################################
#    Object Properties
#################################################################

###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasActionSteps
:hasActionSteps rdf:type owl:ObjectProperty ;
                rdfs:domain :Activity ;
                rdfs:range :Action ;
                rdfs:label "hasActionSteps"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasAugmentation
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


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasDestination
:hasDestination rdf:type owl:ObjectProperty ;
                rdfs:domain :Messages ;
                rdfs:comment "Define the target of the message through IRI"@en ;
                rdfs:label "hasDestination"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasDetactablesType
:hasDetactablesType rdf:type owl:ObjectProperty ;
                    rdfs:domain :Detectable ;
                    rdfs:range :DetectableType ;
                    rdfs:comment "May be either a marker or a workplace anchor relative to the workplace origin"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasInstruction
:hasInstruction rdf:type owl:ObjectProperty ;
                rdfs:domain :Action ;
                rdfs:range :Instruction ;
                rdfs:comment "Directives and prompts for the learner for this particular action step"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasOrigin
:hasOrigin rdf:type owl:ObjectProperty ;
           rdfs:domain :Workplace ;
           rdfs:range :Detectable ;
           rdfs:comment "Define the id of a detectable that marks the world origin for the workplace"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasPoi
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


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasPrimitiveType
:hasPrimitiveType rdf:type owl:ObjectProperty ;
                  rdfs:domain :Predicates ;
                  rdfs:range :Primitives ;
                  rdfs:comment "Type is an instance of primitive.id (1.9.1a)"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasTriggerMode
:hasTriggerMode rdf:type owl:ObjectProperty ;
                rdfs:domain :Trigger ;
                rdfs:range :TriggerMode ;
                rdfs:comment "Define which triggering mode is enabled"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasType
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


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/involveObject
:involveObject rdf:type owl:ObjectProperty ;
               rdfs:domain :Workplace ;
               rdfs:range :Things ;
               rdfs:comment "A workplace is made up of various objects for carrying out the task"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/isActionType
:isActionType rdf:type owl:ObjectProperty ;
              rdfs:domain :Action ;
              rdfs:range :ActionType ;
              rdfs:comment "Define the type of the action"@en ;
              rdfs:label "isActionType"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/isActivating
:isActivating rdf:type owl:ObjectProperty ;
              rdfs:domain [ rdf:type owl:Class ;
                            owl:unionOf ( :Enter
                                          :Exit
                                        )
                          ] ;
              rdfs:range :Activate ;
              rdfs:comment "Augmentations that will be activated"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/isAugmentationType
:isAugmentationType rdf:type owl:ObjectProperty ;
                    rdfs:domain [ rdf:type owl:Class ;
                                  owl:unionOf ( :Activate
                                                :Deactivates
                                              )
                                ] ;
                    rdfs:range :AugmentationType ;
                    rdfs:comment "Specify which augmentation type the id refers to"@en ;
                    rdfs:label "isAugmentationType"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/isDeactivating
:isDeactivating rdf:type owl:ObjectProperty ;
                rdfs:domain [ rdf:type owl:Class ;
                              owl:unionOf ( :Enter
                                            :Exit
                                          )
                            ] ;
                rdfs:range :Deactivates ;
                rdfs:comment "Augmentations that will be deactivated"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/isDisplayedOn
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


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/isLocatedAt
:isLocatedAt rdf:type owl:ObjectProperty ;
             rdfs:domain :Action ;
             rdfs:range :Places ;
             rdfs:comment "Refer to a particular place where the action happens"@en ;
             rdfs:label "isLocatedAt"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/isMessageType
:isMessageType rdf:type owl:ObjectProperty ;
               rdfs:domain :Messages .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/isOwnedBy
:isOwnedBy rdf:type owl:ObjectProperty ;
           rdfs:domain :Devices ;
           rdfs:range :Persons ;
           rdfs:comment "IRI of the owner of a device"@en ;
           rdfs:label "isOwnedBy"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/isReferingTo
:isReferingTo rdf:type owl:ObjectProperty ;
              rdfs:domain :Trigger ;
              rdfs:range [ rdf:type owl:Class ;
                           owl:unionOf ( :Action
                                         :Sensors
                                       )
                         ] .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/isTargeting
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


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/isTriggerType
:isTriggerType rdf:type owl:ObjectProperty ;
               rdfs:domain :Trigger ;
               rdfs:range :TriggerEntityType ;
               rdfs:comment "Specify type of the entity it is sensitive to. It is the type property in IEEE ARLEM"@en ;
               rdfs:label "isTriggerType"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/isTriggeredBy
:isTriggeredBy rdf:type owl:ObjectProperty ;
               rdfs:domain :Action ;
               rdfs:range :Trigger ;
               rdfs:comment "Specifies which different triggers instigate the state change from enter to exit of an action. It is equivalent to 'mode' in IEEE ARLEM"@en ;
               rdfs:label "isTriggeredBy"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/onEnter
:onEnter rdf:type owl:ObjectProperty ;
         rdfs:domain :Action ;
         rdfs:range :Enter ;
         rdfs:label "onEnter"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/onExit
:onExit rdf:type owl:ObjectProperty ;
        rdfs:domain :Action ;
        rdfs:range :Exit ;
        rdfs:label "onExit"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/startWith
:startWith rdf:type owl:ObjectProperty ;
           rdfs:domain :Activity ;
           rdfs:range :Action ;
           rdfs:comment "Reference to the IRI of the action to start with"@en ;
           rdfs:label "startWith"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/useDetactable
:useDetactable rdf:type owl:ObjectProperty ;
               rdfs:domain [ rdf:type owl:Class ;
                             owl:unionOf ( :Persons
                                           :Places
                                           :Things
                                         )
                           ] ;
               rdfs:range :Detectable ;
               rdfs:comment "Specify which detectable shall be used to recognize a place, a person or a thing"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/useDevice
:useDevice rdf:type owl:ObjectProperty ;
           rdfs:domain :Action ;
           rdfs:range :Devices ;
           rdfs:comment "Specify on which device to execute the action"@en ;
           rdfs:label "useDevice"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/useSensor
:useSensor rdf:type owl:ObjectProperty ;
           rdfs:domain :Detectable ;
           rdfs:range :SensorType ;
           rdfs:comment "The type of AR tracking subsystem to be used for its detection, routing the configuration data to the correct detection engine"@en .


#################################################################
#    Data properties
#################################################################

###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/HasPassword
:HasPassword rdf:type owl:DatatypeProperty ;
             rdfs:domain :Sensors ;
             rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasDescription
:hasDescription rdf:type owl:DatatypeProperty ;
                rdfs:domain [ rdf:type owl:Class ;
                              owl:unionOf ( :Activity
                                            :Instruction
                                          )
                            ] ;
                rdfs:range xsd:string ;
                rdfs:comment "More detailed instruction"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasDevice
:hasDevice rdf:type owl:DatatypeProperty ;
           rdfs:domain :Action ;
           rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasElse
:hasElse rdf:type owl:DatatypeProperty ;
         rdfs:domain :Ifs ;
         rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasKey
:hasKey rdf:type owl:DatatypeProperty .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasLanguage
:hasLanguage rdf:type owl:DatatypeProperty ;
             rdfs:domain :Activity ;
             rdfs:range xsd:language .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasMbox
:hasMbox rdf:type owl:DatatypeProperty ;
         rdfs:domain :Persons ;
         rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasMediaURL
:hasMediaURL rdf:type owl:DatatypeProperty ;
             rdfs:domain [ rdf:type owl:Class ;
                           owl:unionOf ( :Activate
                                         :Deactivates
                                       )
                         ] ;
             rdfs:range xsd:anyURI ;
             rdfs:comment "URL from which to load a JPEG or PNG image or MP4 video file"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasMode
:hasMode rdf:type owl:DatatypeProperty ;
         rdfs:domain :Trigger ;
         rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasName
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


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasOption
:hasOption rdf:type owl:DatatypeProperty ;
           rdfs:domain [ rdf:type owl:Class ;
                         owl:unionOf ( :Activate
                                       :Deactivates
                                     )
                       ] ;
           rdfs:range xsd:string ;
           rdfs:comment "Configuration option for the augmentation"@en ;
           rdfs:label "hasOption"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasPersona
:hasPersona rdf:type owl:DatatypeProperty ;
            rdfs:domain :Persons ;
            rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasScale
:hasScale rdf:type owl:DatatypeProperty ;
          rdfs:domain [ rdf:type owl:Class ;
                        owl:unionOf ( :Predicates
                                      :Warnings
                                    )
                      ] ;
          rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasSymbol
:hasSymbol rdf:type owl:DatatypeProperty ;
           rdfs:domain :Warnings ;
           rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasTarget
:hasTarget rdf:type owl:DatatypeProperty ;
           rdfs:domain [ rdf:type owl:Class ;
                         owl:unionOf ( :Activate
                                       :Deactivates
                                       :Messages
                                     )
                       ] ;
           rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasThen
:hasThen rdf:type owl:DatatypeProperty ;
         rdfs:domain :Ifs ;
         rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasTitle
:hasTitle rdf:type owl:DatatypeProperty ;
          rdfs:domain :Instruction ;
          rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasTwitter
:hasTwitter rdf:type owl:DatatypeProperty ;
            rdfs:domain :Persons ;
            rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasType
:hasType rdf:type owl:DatatypeProperty ;
         rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasUrl
:hasUrl rdf:type owl:DatatypeProperty ;
        rdfs:domain [ rdf:type owl:Class ;
                      owl:unionOf ( :Apps
                                    :Ifs
                                    :Predicates
                                    :Sensors
                                  )
                    ] ;
        rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasUsername
:hasUsername rdf:type owl:DatatypeProperty ;
             rdfs:domain :Sensors ;
             rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasViewport
:hasViewport rdf:type owl:DatatypeProperty ;
             rdfs:domain [ rdf:type owl:Class ;
                           owl:unionOf ( :Action
                                         :Deactivates
                                       )
                         ] ;
             rdfs:range xsd:string .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasWorkplace
:hasWorkplace rdf:type owl:DatatypeProperty ;
              rdfs:domain :Activity ;
              rdfs:range xsd:anyURI .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasX-offset
:hasX-offset rdf:type owl:DatatypeProperty ;
             rdfs:domain :Poi ;
             rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasX-rotation
:hasX-rotation rdf:type owl:DatatypeProperty ;
               rdfs:domain :Poi ;
               rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasX-size
:hasX-size rdf:type owl:DatatypeProperty ;
           rdfs:domain :Primitives ;
           rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasY-offset
:hasY-offset rdf:type owl:DatatypeProperty ;
             rdfs:domain :Poi ;
             rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasY-rotation
:hasY-rotation rdf:type owl:DatatypeProperty ;
               rdfs:domain :Poi ;
               rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasY-size
:hasY-size rdf:type owl:DatatypeProperty ;
           rdfs:domain :Primitives ;
           rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasZ-offset
:hasZ-offset rdf:type owl:DatatypeProperty ;
             rdfs:domain :Poi ;
             rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasZ-rotation
:hasZ-rotation rdf:type owl:DatatypeProperty ;
               rdfs:domain :Poi ;
               rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hasZ-size
:hasZ-size rdf:type owl:DatatypeProperty ;
           rdfs:domain :Primitives ;
           rdfs:range xsd:float .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/shouldSelfRemove
:shouldSelfRemove rdf:type owl:DatatypeProperty ;
                  rdfs:domain [ rdf:type owl:Class ;
                                owl:unionOf ( :Enter
                                              :Exit
                                            )
                              ] ;
                  rdfs:range xsd:boolean ;
                  rdfs:label "shouldSelfRemove"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/visibilityTime
:visibilityTime rdf:type owl:DatatypeProperty ;
                rdfs:domain :Trigger ;
                rdfs:range xsd:integer ;
                rdfs:comment "For 'detect' triggers, a duration for the gaze lock may be specified"@en ;
                rdfs:label "visibilityTime"@en .


#################################################################
#    Classes
#################################################################

###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Action
:Action rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/ActionType
:ActionType rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Activate
:Activate rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Activity
:Activity rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Apps
:Apps rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/AugmentationType
:AugmentationType rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Deactivates
:Deactivates rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Detectable
:Detectable rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/DetectableType
:DetectableType rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Devices
:Devices rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Enter
:Enter rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Exit
:Exit rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Ifs
:Ifs rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Instruction
:Instruction rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Messages
:Messages rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Persons
:Persons rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Places
:Places rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Poi
:Poi rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Predicates
:Predicates rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Primitives
:Primitives rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/SensorType
:SensorType rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Sensors
:Sensors rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Things
:Things rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Trigger
:Trigger rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/TriggerEntityType
:TriggerEntityType rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/TriggerMode
:TriggerMode rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/ViewportType
:ViewportType rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Warnings
:Warnings rdf:type owl:Class .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/Workplace
:Workplace rdf:type owl:Class .


#################################################################
#    Individuals
#################################################################

###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/AR_interface
:AR_interface rdf:type owl:NamedIndividual ,
                       :Apps ;
              :hasName "HELP - XR" ;
              :hasType "prefab" ;
              :hasUrl "https://helpxr.univ-lorraine.fr/#features" ;
              rdfs:label "interface_AR" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/ComposerAnchor
:ComposerAnchor rdf:type owl:NamedIndividual ,
                         :Detectable ;
                :hasDetactablesType :anchor ;
                :useSensor :tracking .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/FrontComposer
:FrontComposer rdf:type owl:NamedIndividual ,
                        :Places ;
               :useDetactable :ComposerAnchor ;
               :hasName "Standing position in front of the 3devo Composer"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/LF2LAnchor
:LF2LAnchor rdf:type owl:NamedIndividual ,
                     :Detectable ;
            :hasDetactablesType :anchor ;
            :useSensor :tracking .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/WN_1
:WN_1 rdf:type owl:NamedIndividual ,
               :Warnings ;
      :hasScale 2.0 ;
      :hasSymbol "heating" ;
      :hasType "image" ;
      rdfs:label "heatingWarning" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/WN_2
:WN_2 rdf:type owl:NamedIndividual ,
               :Warnings ;
      :hasScale 2.0 ;
      :hasSymbol "movingparts" ;
      :hasType "image" ;
      rdfs:label "movingPartsWarning" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/act_1
:act_1 rdf:type owl:NamedIndividual ,
                :Activity ;
       :startWith :action1 ;
       :hasDescription "3D printing with filament extrusion is a process that allows creating three-dimensional objects from plastic filament" ;
       :hasLanguage ""@en ;
       :hasName "Using the 3devo Composer 350" ;
       :hasWorkplace "http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/wp_1" ;
       rdfs:label "filamentExtrusionWith3devo" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/action1
:action1 rdf:type owl:NamedIndividual ,
                  :Action ;
         :hasInstruction :instruction_power_on ;
         :isActionType :type_action ;
         :isDisplayedOn :viewport_action ;
         :isTriggeredBy :trigger1 ;
         :onEnter :enter1 ;
         :onExit :exit1 ;
         :useDevice :hololens78459 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/action2
:action2 rdf:type owl:NamedIndividual ,
                  :Action ;
         :hasInstruction :instruction_load_filament ;
         :isActionType :type_action ;
         :isDisplayedOn :viewport_action ;
         :onEnter :enter2 ;
         :onExit :exit2 ;
         :useDevice :hololens78459 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/action3
:action3 rdf:type owl:NamedIndividual ,
                  :Action ;
         :hasInstruction :instruction_preheat ;
         :isActionType :type_action ;
         :isDisplayedOn :viewport_action ;
         :onEnter :enter3 ;
         :onExit :exit3 ;
         :useDevice :hololens78459 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/action4
:action4 rdf:type owl:NamedIndividual ,
                  :Action ;
         :hasInstruction :instruction_prepare_model ;
         :isActionType :type_action ;
         :isDisplayedOn :viewport_action ;
         :onEnter :enter4 ;
         :onExit :exit4 ;
         :useDevice :hololens78459 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/action5
:action5 rdf:type owl:NamedIndividual ,
                  :Action ;
         :hasInstruction :instruction_start_print ;
         :isActionType :type_action ;
         :isDisplayedOn :viewport_action ;
         :onEnter :enter5 ;
         :onExit :exit5 ;
         :useDevice :hololens78459 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/activate1
:activate1 rdf:type owl:NamedIndividual ,
                    :Activate ;
           :hasAugmentation :blinkingButton ;
           :hasPoi :poi_power_button ;
           :isAugmentationType :augmentation_type_action ;
           :isDisplayedOn :viewport_action ;
           :isTargeting :composer350 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/activate2
:activate2 rdf:type owl:NamedIndividual ,
                    :Activate ;
           :hasAugmentation :blinkingArea ;
           :hasPoi :poi_filament_loading ;
           :isAugmentationType :augmentation_type_action ;
           :isDisplayedOn :viewport_action ;
           :isTargeting :composer350 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/activate3
:activate3 rdf:type owl:NamedIndividual ,
                    :Activate ;
           :hasAugmentation :blinkingButton ;
           :hasPoi :poi_heating_controls ;
           :isAugmentationType :augmentation_type_action ;
           :isDisplayedOn :viewport_action ;
           :isTargeting :composer350 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/activate4
:activate4 rdf:type owl:NamedIndividual ,
                    :Activate ;
           :hasAugmentation :textLabel ;
           :isAugmentationType :augmentation_type_action ;
           :isDisplayedOn :viewport_action ;
           :isTargeting :computer_01 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/activate5
:activate5 rdf:type owl:NamedIndividual ,
                    :Activate ;
           :hasAugmentation :blinkingButton ;
           :hasPoi :poi_print_button ;
           :isAugmentationType :augmentation_type_action ;
           :isDisplayedOn :viewport_action ;
           :isTargeting :composer350 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/anchor
:anchor rdf:type owl:NamedIndividual ,
                 :DetectableType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/animation
:animation rdf:type owl:NamedIndividual ,
                    :Primitives ;
           :hasX-size "0.01"@en ;
           :hasY-size "0.01"@en ;
           :hasZ-size "0.01"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/augmentation_type_action
:augmentation_type_action rdf:type owl:NamedIndividual ,
                                   :AugmentationType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/augmentation_type_predicate
:augmentation_type_predicate rdf:type owl:NamedIndividual ,
                                      :AugmentationType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/augmentation_type_primitive
:augmentation_type_primitive rdf:type owl:NamedIndividual ,
                                      :AugmentationType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/augmentation_type_warning
:augmentation_type_warning rdf:type owl:NamedIndividual ,
                                    :AugmentationType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/blinkingArea
:blinkingArea rdf:type owl:NamedIndividual ,
                       :Predicates ;
              :hasPrimitiveType :animation ;
              :hasScale 1 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/blinkingButton
:blinkingButton rdf:type owl:NamedIndividual ,
                         :Predicates ;
                :hasPrimitiveType :animation ;
                :hasScale 1 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/composer350
:composer350 rdf:type owl:NamedIndividual ,
                      :Things ;
             :useDetactable :ComposerAnchor ;
             :hasName "3devo Composer 350"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/computer_01
:computer_01 rdf:type owl:NamedIndividual ,
                      :Things ;
             :hasName "Control computer" ;
             rdfs:label "computer" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/deactivate1
:deactivate1 rdf:type owl:NamedIndividual ,
                      :Deactivates ;
             :hasAugmentation :blinkingButton ;
             :hasPoi :poi_power_button ;
             :isAugmentationType :augmentation_type_action ;
             :isDisplayedOn :viewport_action ;
             :isTargeting :composer350 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/deactivate2
:deactivate2 rdf:type owl:NamedIndividual ,
                      :Deactivates ;
             :hasAugmentation :blinkingArea ;
             :hasPoi :poi_filament_loading ;
             :isAugmentationType :augmentation_type_action ;
             :isDisplayedOn :viewport_action ;
             :isTargeting :composer350 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/deactivate3
:deactivate3 rdf:type owl:NamedIndividual ,
                      :Deactivates ;
             :hasAugmentation :blinkingButton ;
             :hasPoi :poi_heating_controls ;
             :isAugmentationType :augmentation_type_action ;
             :isDisplayedOn :viewport_action ;
             :isTargeting :composer350 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/deactivate4
:deactivate4 rdf:type owl:NamedIndividual ,
                      :Deactivates ;
             :hasAugmentation :textLabel ;
             :isAugmentationType :augmentation_type_action ;
             :isDisplayedOn :viewport_action ;
             :isTargeting :computer_01 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/deactivate5
:deactivate5 rdf:type owl:NamedIndividual ,
                      :Deactivates ;
             :hasAugmentation :blinkingButton ;
             :hasPoi :poi_print_button ;
             :isAugmentationType :augmentation_type_action ;
             :isDisplayedOn :viewport_action ;
             :isTargeting :composer350 .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/enter1
:enter1 rdf:type owl:NamedIndividual ,
                 :Enter ;
        :isActivating :activate1 ;
        :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/enter2
:enter2 rdf:type owl:NamedIndividual ,
                 :Enter ;
        :isActivating :activate2 ;
        :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/enter3
:enter3 rdf:type owl:NamedIndividual ,
                 :Enter ;
        :isActivating :activate3 ;
        :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/enter4
:enter4 rdf:type owl:NamedIndividual ,
                 :Enter ;
        :isActivating :activate4 ;
        :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/enter5
:enter5 rdf:type owl:NamedIndividual ,
                 :Enter ;
        :isActivating :activate5 ;
        :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/exit1
:exit1 rdf:type owl:NamedIndividual ,
                :Exit ;
       :isDeactivating :deactivate1 ;
       :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/exit2
:exit2 rdf:type owl:NamedIndividual ,
                :Exit ;
       :isDeactivating :deactivate2 ;
       :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/exit3
:exit3 rdf:type owl:NamedIndividual ,
                :Exit ;
       :isDeactivating :deactivate3 ;
       :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/exit4
:exit4 rdf:type owl:NamedIndividual ,
                :Exit ;
       :isDeactivating :deactivate4 ;
       :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/exit5
:exit5 rdf:type owl:NamedIndividual ,
                :Exit ;
       :isDeactivating :deactivate5 ;
       :shouldSelfRemove "false"^^xsd:boolean .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/hololens78459
:hololens78459 rdf:type owl:NamedIndividual ,
                        :Devices ;
               :hasName "LF2L HoloLens 2"@en ;
               :hasType "hololens"@en ;
               rdfs:label "LF2L HoloLens 2"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/instruction_load_filament
:instruction_load_filament rdf:type owl:NamedIndividual ,
                                    :Instruction ;
                           :hasDescription "Insert the filament spool into the designated holder and feed the filament into the loading mechanism" ;
                           :hasTitle "Load filament" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/instruction_power_on
:instruction_power_on rdf:type owl:NamedIndividual ,
                               :Instruction ;
                      :hasDescription "Press the power button to turn on the 3devo Composer 350" ;
                      :hasTitle "Power on" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/instruction_preheat
:instruction_preheat rdf:type owl:NamedIndividual ,
                              :Instruction ;
                     :hasDescription "Set the desired temperature for the nozzle and build plate using the control panel" ;
                     :hasTitle "Preheat" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/instruction_prepare_model
:instruction_prepare_model rdf:type owl:NamedIndividual ,
                                    :Instruction ;
                           :hasDescription "Load your 3D model file into the slicing software and configure the print settings" ;
                           :hasTitle "Prepare model" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/instruction_start_print
:instruction_start_print rdf:type owl:NamedIndividual ,
                                  :Instruction ;
                         :hasDescription "Press the start button on the control panel to begin the printing process" ;
                         :hasTitle "Start print" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/mapping
:mapping rdf:type owl:NamedIndividual ,
                  :SensorType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/marker
:marker rdf:type owl:NamedIndividual ,
                 :DetectableType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/poi_filament_loading
:poi_filament_loading rdf:type owl:NamedIndividual ,
                               :Poi ;
                      :hasX-offset "0.5"@en ;
                      :hasX-rotation "0"@en ;
                      :hasY-offset "1.2"@en ;
                      :hasY-rotation "0"@en ;
                      :hasZ-offset "0.8"@en ;
                      :hasZ-rotation "0"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/poi_heating_controls
:poi_heating_controls rdf:type owl:NamedIndividual ,
                               :Poi ;
                      :hasX-offset "0.6"@en ;
                      :hasX-rotation "0"@en ;
                      :hasY-offset "0.4"@en ;
                      :hasY-rotation "0"@en ;
                      :hasZ-offset "1.0"@en ;
                      :hasZ-rotation "0"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/poi_power_button
:poi_power_button rdf:type owl:NamedIndividual ,
                           :Poi ;
                  :hasX-offset "0.2"@en ;
                  :hasX-rotation "0"@en ;
                  :hasY-offset "0.5"@en ;
                  :hasY-rotation "0"@en ;
                  :hasZ-offset "0.1"@en ;
                  :hasZ-rotation "0"@en .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/poi_print_button
:poi_print_button rdf:type owl:NamedIndividual ,
                           :Poi .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/sensor_temperature
:sensor_temperature rdf:type owl:NamedIndividual ,
                             :Sensors ;
                    :hasKey "temperature" ;
                    :hasUrl "mqtt://broker.example.com:1883" ;
                    :hasUsername "user" ;
                    :hasPassword "****" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/textLabel
:textLabel rdf:type owl:NamedIndividual ,
                    :Predicates .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/tracking
:tracking rdf:type owl:NamedIndividual ,
                   :SensorType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/trigger1
:trigger1 rdf:type owl:NamedIndividual ,
                   :Trigger ;
          :hasTriggerMode :trigger_click ;
          :isReferingTo :action1 ;
          :isTriggerType :triggerType_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/trigger2
:trigger2 rdf:type owl:NamedIndividual ,
                   :Trigger ;
          :hasTriggerMode :trigger_click ;
          :isReferingTo :action2 ;
          :isTriggerType :triggerType_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/trigger3
:trigger3 rdf:type owl:NamedIndividual ,
                   :Trigger ;
          :hasTriggerMode :trigger_click ;
          :isReferingTo :action3 ;
          :isTriggerType :triggerType_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/trigger4
:trigger4 rdf:type owl:NamedIndividual ,
                   :Trigger ;
          :hasTriggerMode :trigger_click ;
          :isReferingTo :action4 ;
          :isTriggerType :triggerType_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/trigger5
:trigger5 rdf:type owl:NamedIndividual ,
                   :Trigger ;
          :hasTriggerMode :trigger_click ;
          :isReferingTo :action5 ;
          :isTriggerType :triggerType_action .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/triggerType_action
:triggerType_action rdf:type owl:NamedIndividual ,
                             :TriggerEntityType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/triggerType_tangible
:triggerType_tangible rdf:type owl:NamedIndividual ,
                               :TriggerEntityType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/trigger_click
:trigger_click rdf:type owl:NamedIndividual ,
                        :TriggerMode .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/type_action
:type_action rdf:type owl:NamedIndividual ,
                      :ActionType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/type_reaction
:type_reaction rdf:type owl:NamedIndividual ,
                        :ActionType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/type_warning
:type_warning rdf:type owl:NamedIndividual ,
                       :ActionType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/viewport_action
:viewport_action rdf:type owl:NamedIndividual ,
                          :ViewportType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/viewport_reaction
:viewport_reaction rdf:type owl:NamedIndividual ,
                            :ViewportType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/viewport_warnings
:viewport_warnings rdf:type owl:NamedIndividual ,
                            :ViewportType .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/warning_high_temp
:warning_high_temp rdf:type owl:NamedIndividual ,
                            :Warnings ;
                   :hasScale 2.0 ;
                   :hasSymbol "high_temp" ;
                   :hasType "image" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/warning_hot_surface
:warning_hot_surface rdf:type owl:NamedIndividual ,
                              :Warnings ;
                     :hasScale 2.0 ;
                     :hasSymbol "hot_surface" ;
                     :hasType "image" .


###  http://www.semanticweb.org/lf2l/ontologies/2025/4/3devo-composer-350-ontology/wp_1
:wp_1 rdf:type owl:NamedIndividual ,
               :Workplace ;
      :hasOrigin :LF2LAnchor ;
      :hasName "Lorraine Fab Living Lab" ;
      rdfs:label "Lorraine Fab Living Lab" .


###  Generated by the OWL API (version 4.5.29.2024-05-13T12:11:03Z) https://github.com/owlcs/owlapi
"""