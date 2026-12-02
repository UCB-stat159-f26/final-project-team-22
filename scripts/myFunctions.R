# install and load required packages
install.packages(c("tidyverse","moments"))
library(tidyverse)
library(moments)
#' @title cleanRawStopData
#' @description Cleans the first raw stop dataset
#' @param stopData The stop dataset (data frame)
#' @return The cleaned raw stop dataset
cleanRawStopData <- function(stopData){
  stopData=distinct(stopData,LEA_RecordID,.keep_all=TRUE)
  data.frame(stopDuration=stopData$DurationOfStop,
    callForService=stopData$RespToServiceCall=="Yes")
  }
#' @title cleanRawStopData2
#' @description Cleans the second raw stop dataset
#' @param stopData The stop dataset (data frame)
#' @return The cleaned raw stop dataset
cleanRawStopData2 <- function(stopData){
  stopData=distinct(stopData,LEA_Record_ID,.keep_all=TRUE)
  data.frame(stopDuration=stopData$StopDuration,
    callForService=stopData$CallForService=="Y")
  }
#' @title cleanUseOfForceData
#' @description Cleans the use of force dataset
#' @param useOfForce The use of force dataset (data frame)
#' @return The cleaned use of force dataset
cleanUseOfForceData <- function(useOfForce){
  useOfForce=distinct(useOfForce,Subject_Incident.Number,.keep_all=TRUE)
  useOfForce |>
  filter(
    !is.na(Subject_Incident.Number))
  useOfForce[c("Sex","Race")] |> na.omit()
  }