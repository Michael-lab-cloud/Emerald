
targetScope = 'resourceGroup'

@description('Azure region for Emerald resources')
param location string = 'westus'

@description('Name of the App Service Plan')
param appServicePlanName string = 'asp-emerald-${location}'

resource appServicePlan 'Microsoft.Web/serverfarms@2023-12-01' = {
  name: appServicePlanName
  location: location
  sku: {
    name: 'B1'
    tier: 'Basic'
  }
  kind: 'linux'
  properties: {
    reserved: true
  }
}

@description('Name of the Emerald Web App')
param webAppName string = 'emerald-resume-${location}'

resource webApp 'Microsoft.Web/sites@2023-12-01' = {
  name: webAppName
  location: location
  kind: 'app,linux'
  properties: {
    serverFarmId: appServicePlan.id
    siteConfig: {
      linuxFxVersion: 'PYTHON|3.13'
      alwaysOn: true
    }
    httpsOnly: true
  }
}
